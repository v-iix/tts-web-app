import qrcode
from io import BytesIO
import base64
import requests
import time
import hashlib
import xml.etree.ElementTree as ET
from flask import current_app


class PaymentService:
    def create_payment_qrcode(self, order_id, amount):
        """创建支付二维码（模拟实现）"""
        # 在实际应用中，这里应该调用微信支付API生成真正的支付二维码
        # 这里使用模拟实现

        # 生成支付URL（模拟）
        payment_url = f"weixin://wxpay/bizpayurl?pr={order_id}"

        # 生成二维码
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(payment_url)
        qr.make(fit=True)

        # 创建二维码图片
        img = qr.make_image(fill_color="black", back_color="white")

        # 保存二维码图片
        qr_filename = f"static/qrcodes/{order_id}.png"
        img.save(qr_filename)

        # 返回二维码URL
        return f"/{qr_filename}"

    def check_payment_status(self, order_id):
        """检查支付状态（模拟实现）"""
        # 在实际应用中，这里应该调用微信支付API检查真实的支付状态
        # 这里使用模拟实现 - 假设5秒后自动支付成功

        # 模拟支付处理时间
        time.sleep(3)
        return True  # 模拟支付成功

    def create_wechat_payment(self, order_id, amount, description):
        """创建微信支付订单（实际实现）"""
        # 微信支付API参数
        params = {
            "appid": current_app.config["WECHAT_APPID"],
            "mch_id": current_app.config["WECHAT_MCHID"],
            "nonce_str": self.generate_nonce_str(),
            "body": description,
            "out_trade_no": order_id,
            "total_fee": int(amount * 100),  # 转换为分
            "spbill_create_ip": "127.0.0.1",
            "notify_url": "https://your-domain.com/api/wechat-notify",
            "trade_type": "NATIVE",
        }

        # 生成签名
        params["sign"] = self.generate_sign(params)

        # 转换为XML
        xml_data = self.dict_to_xml(params)

        # 调用微信支付API
        try:
            response = requests.post(
                "https://api.mch.weixin.qq.com/pay/unifiedorder",
                data=xml_data.encode("utf-8"),
                headers={"Content-Type": "application/xml"},
            )

            # 解析响应
            root = ET.fromstring(response.text)
            code_url = root.find("code_url").text

            return code_url

        except Exception as e:
            print(f"微信支付API调用失败: {e}")
            return None

    def generate_nonce_str(self, length=32):
        """生成随机字符串"""
        import random
        import string

        return "".join(
            random.choice(string.ascii_letters + string.digits) for _ in range(length)
        )

    def generate_sign(self, params):
        """生成签名"""
        # 按参数名排序
        sorted_params = sorted(params.items())
        # 拼接字符串
        string_sign = "&".join([f"{k}={v}" for k, v in sorted_params if v])
        # 添加API密钥
        string_sign += f"&key={current_app.config['WECHAT_API_KEY']}"
        # MD5加密
        return hashlib.md5(string_sign.encode("utf-8")).hexdigest().upper()

    def dict_to_xml(self, params):
        """字典转XML"""
        xml = ["<xml>"]
        for k, v in params.items():
            xml.append(f"<{k}><![CDATA[{v}]]></{k}>")
        xml.append("</xml>")
        return "".join(xml)
