import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or "your-secret-key-here"
    SQLALCHEMY_DATABASE_URI = (
        os.environ.get("DATABASE_URL") or "sqlite:///tts_orders.db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # 微信支付配置
    WECHAT_APPID = os.environ.get("WECHAT_APPID", "your-wechat-appid")
    WECHAT_MCHID = os.environ.get("WECHAT_MCHID", "your-wechat-mchid")
    WECHAT_API_KEY = os.environ.get("WECHAT_API_KEY", "your-wechat-api-key")

    # 价格配置
    PRICE_PER_CHAR = 0.10  # 每字符0.10元
    MINIMUM_COST = 1.00  # 最低消费1元
