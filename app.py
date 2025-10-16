from flask import Flask, render_template, request, jsonify, send_file
import os
import uuid
from datetime import datetime, timedelta
import threading
from services.tts_service import TTSService
from services.payment_service import PaymentService
from models.order import Order, db
from dotenv import load_dotenv
import config
import logging
from logging.handlers import RotatingFileHandler


# 加载环境变量
load_dotenv()

# 配置日志系统
if not os.path.exists("logs"):
    os.makedirs("logs")

# 文件日志处理器
file_handler = RotatingFileHandler(
    "logs/tts_app.log", maxBytes=1024 * 1024 * 10, backupCount=10  # 10MB
)
file_handler.setFormatter(
    logging.Formatter(
        "%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]"
    )
)
file_handler.setLevel(logging.INFO)

# 配置根日志记录器
root_logger = logging.getLogger()
# 清除已有的处理器（避免重复记录）
if root_logger.handlers:
    for handler in root_logger.handlers[:]:
        root_logger.removeHandler(handler)

# 添加文件处理器
root_logger.addHandler(file_handler)
root_logger.setLevel(logging.INFO)

# 控制台日志处理器
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_handler.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))
root_logger.addHandler(console_handler)

app = Flask(__name__)
app.config.from_object(config.Config)
db.init_app(app)

# 初始化服务
tts_service = TTSService()
payment_service = PaymentService()

# 创建上传目录
os.makedirs("static/audio", exist_ok=True)
os.makedirs("static/qrcodes", exist_ok=True)


class ProductionConfig:
    DEBUG = True
    TESTING = False
    SECRET_KEY = os.environ.get("SECRET_KEY", "fallback-secret-key")

    # 针对Waitress的优化配置
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB最大请求大小
    JSONIFY_PRETTYPRINT_REGULAR = False  # 生产环境关闭美化输出


app.config.from_object(ProductionConfig)


@app.route("/")
def index():
    # return {"status": "ok", "message": "TTS Service Running with Waitress"}
    return render_template("index.html")


@app.route("/api/create-order", methods=["POST"])
def create_order():
    """创建订单并生成支付二维码"""
    try:
        data = request.get_json()
        text = data.get("text", "").strip()
        voice_type = data.get("voiceType", "female1")
        speed = data.get("speed", 1.0)
        pitch = data.get("pitch", 1.0)
        cost = data.get("cost", 1.0)

        if not text:
            return jsonify({"success": False, "message": "文本内容不能为空"})

        # 创建订单
        order_id = str(uuid.uuid4())[:8].upper()
        order = Order(
            id=order_id,
            text=text,
            voice_type=voice_type,
            speed=speed,
            pitch=pitch,
            cost=cost,
            status="pending",
            created_at=datetime.now(),
            expires_at=datetime.now() + timedelta(minutes=30),
        )

        db.session.add(order)
        db.session.commit()

        # 生成支付二维码
        qr_code_url = payment_service.create_payment_qrcode(order_id, cost)

        return jsonify({"success": True, "orderId": order_id, "qrCodeUrl": qr_code_url})

    except Exception as e:
        return jsonify({"success": False, "message": str(e)})


@app.route("/api/check-payment", methods=["GET"])
def check_payment():
    """检查支付状态"""
    order_id = request.args.get("orderId")

    if not order_id:
        return jsonify({"paid": False, "expired": False})

    order = Order.query.get(order_id)
    if not order:
        return jsonify({"paid": False, "expired": False})

    # 检查是否过期
    if datetime.now() > order.expires_at:
        order.status = "expired"
        db.session.commit()
        return jsonify({"paid": False, "expired": True})

    # 检查支付状态（这里需要集成微信支付API的实际检查逻辑）
    paid = payment_service.check_payment_status(order_id)

    if paid and order.status == "pending":
        order.status = "paid"
        order.paid_at = datetime.now()
        db.session.commit()

        # 异步生成语音
        threading.Thread(
            target=generate_audio_async,
            args=(order_id, order.text, order.voice_type, order.speed, order.pitch),
        ).start()

    return jsonify({"paid": paid, "expired": False})


@app.route("/api/get-audio", methods=["GET"])
def get_audio():
    """获取生成的音频文件"""
    order_id = request.args.get("orderId")

    if not order_id:
        return jsonify({"success": False, "message": "订单ID不能为空"})

    order = Order.query.get(order_id)
    if not order or order.status != "completed":
        return jsonify({"success": False, "message": "音频尚未生成完成"})

    audio_url = f"/static/audio/{order_id}.mp3"
    return jsonify({"success": True, "audioUrl": audio_url})


@app.route("/static/audio/<filename>")
def serve_audio(filename):
    """提供音频文件访问"""
    return send_file(f"static/audio/{filename}")


def generate_audio_async(order_id, text, voice_type, speed, pitch):
    """异步生成音频"""
    try:
        # 生成音频文件
        audio_path = f"static/audio/{order_id}.mp3"
        success = tts_service.generate_audio(
            text=text,
            output_path=audio_path,
            voice_type=voice_type,
            speed=speed,
            pitch=pitch,
        )

        if success:
            # 更新订单状态
            order = Order.query.get(order_id)
            if order:
                order.status = "completed"
                order.completed_at = datetime.now()
                db.session.commit()
        else:
            # 生成失败
            order = Order.query.get(order_id)
            if order:
                order.status = "failed"
                db.session.commit()

    except Exception as e:
        print(f"生成音频失败: {e}")
        order = Order.query.get(order_id)
        if order:
            order.status = "failed"
            db.session.commit()


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    # 开发环境仍然使用Flask开发服务器
    app.run(host="0.0.0.0", port=5000)
