import time
from flask import (
    Flask,
    request,
    jsonify,
    send_file,
    send_from_directory,
)
import os
import uuid
import asyncio
from datetime import datetime, timedelta
from services.tts_service import EdgeTTSService
from models.order import TTSOrder, db
from dotenv import load_dotenv
import config
import logging
from logging.handlers import RotatingFileHandler
from flask_cors import CORS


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

# 配置CORS, 允许所有跨域
CORS(
    app,
    resources={
        r"/api/*": {
            "origins": [
                "*",
            ],
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization", "X-Requested-With"],
        }
    },
)

# 初始化服务
tts_service = EdgeTTSService()

# 创建上传目录
os.makedirs("static/audio", exist_ok=True)


class ProductionConfig:
    DEBUG = False
    TESTING = False
    SECRET_KEY = os.environ.get("SECRET_KEY", "fallback-secret-key")

    # 针对Waitress的优化配置
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB最大请求大小
    JSONIFY_PRETTYPRINT_REGULAR = False  # 生产环境关闭美化输出


app.config.from_object(ProductionConfig)


# flask 默认静态文件夹 static 位于根目录，现更改为　tts-react/build/static，打包后直接可使用，不再需要 react-build 目录
app.static_folder = "tts-react/build/static"


@app.route("/")
def serve_index():
    return send_from_directory("tts-react/build", "index.html")


# 获取可用语音类型列表
@app.route("/api/available-voices", methods=["GET"])
def get_available_voices():
    """获取可用的语音类型列表"""
    try:
        voice_types = asyncio.run(tts_service.async_get_available_voices())
        return jsonify({"success": True, "voiceTypes": voice_types})
    except Exception as e:
        app.logger.error(f"获取语音类型失败: {e}")
        return jsonify({"success": False, "message": str(e)})


@app.route("/api/create-order", methods=["POST"])
def create_order():
    """创建请求"""
    try:
        data = request.get_json()
        text = data.get("text", "").strip()
        voice_type = data.get("voiceType", "zh-CN-XiaoxiaoNeural")
        speed = data.get("speed", 1.0)
        pitch = data.get("pitch", 1.0)
        # 获取客户端IP
        client_ip = request.remote_addr

        if not text:
            return jsonify({"success": False, "message": "文本内容不能为空"})

        # 创建请求
        order_id = str(uuid.uuid4())[:8].upper()
        order = TTSOrder(
            id=order_id,
            text=text,
            voice_type=voice_type,
            speed=speed,
            pitch=pitch,
            status="waiting",
            created_at=datetime.now(),
            expires_at=datetime.now() + timedelta(minutes=30),
            client_ip=client_ip,
        )

        db.session.add(order)
        db.session.commit()

        return jsonify({"success": True, "orderId": order_id})

    except Exception as e:
        app.logger.error(f"创建请求失败: {e}")
        # TODO: 生产环境下，不能返回详细错误信息
        return jsonify({"success": False, "message": str(e)})
        # return jsonify({"success": False, "message": "创建请求失败"})


@app.route("/api/generate-audio", methods=["POST"])
def generate_audio():
    """生成音频文件"""
    data = request.get_json()
    order_id = data.get("orderId")

    if not order_id:
        return jsonify({"success": False, "message": "没有请求编号"})

    order = TTSOrder.query.get(order_id)
    if not order:
        return jsonify(
            {"success": False, "message": f"没有找到编号为{order_id}的请求记录"}
        )

    if order.status == "waiting":
        generater(order_id, order.text, order.voice_type, order.speed, order.pitch)

    # 最长等待10分钟
    max_wait_time = 600  # 10分钟
    start_time = time.time()

    db.session.refresh(order)

    while True:
        # 使用 with app.app_context() 包裹，否则不能查询到最新数据
        with app.app_context():
            refreshed_order = TTSOrder.query.get(order_id)
            if refreshed_order.status == "completed":
                return jsonify({"success": True, "message": "音频生成成功"})

        # 检查是否超时
        if time.time() - start_time > max_wait_time:
            return jsonify({"success": False, "message": "生成超时"})
        time.sleep(1)


def generater(order_id, text, voice_type, speed, pitch):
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

        with app.app_context():
            if success:
                # 更新请求状态
                order = TTSOrder.query.get(order_id)
                if order:
                    order.status = "completed"
                    order.completed_at = datetime.now()
                    db.session.commit()
            else:
                # 生成失败
                order = TTSOrder.query.get(order_id)
                if order:
                    order.status = "failed"
                    db.session.commit()

    except Exception as e:
        # 记录日志
        app.logger.error(f"生成音频失败: {e}")
        # 在异常处理中也需要应用上下文
        try:
            with app.app_context():
                order = TTSOrder.query.get(order_id)
                if order:
                    order.status = "failed"
                    db.session.commit()
        except Exception as e:
            # 记录日志
            app.logger.error(f"更新请求状态失败: {e}")


@app.route("/api/get-audio", methods=["GET"])
def get_audio():
    """获取生成的音频文件"""
    order_id = request.args.get("orderId")

    if not order_id:
        return jsonify({"success": False, "message": "请求ID不能为空"})

    order = TTSOrder.query.get(order_id)
    if not order or order.status != "completed":
        return jsonify({"success": False, "message": "音频尚未生成完成"})

    audio_url = f"/static/audio/{order_id}.mp3"
    return jsonify({"success": True, "audioUrl": audio_url})


@app.route("/static/audio/<filename>")
def serve_audio(filename):
    """提供音频文件访问"""
    return send_file(
        f"static/audio/{filename}",
        as_attachment=True,
        download_name="tts_audio.mp3",  # 下载文件名指定为tts_audio.mp3
    )


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    # 开发环境仍然使用Flask开发服务器
    app.run(host="0.0.0.0", port=5000)
