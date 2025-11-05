import os
from dotenv import load_dotenv
from urllib.parse import quote_plus

load_dotenv()


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or "your-secret-key-here"

    # MySQL 配置
    MYSQL_HOST = os.environ.get("MYSQL_HOST", "localhost")
    MYSQL_PORT = int(os.environ.get("MYSQL_PORT", 3306))
    MYSQL_USER = os.environ.get("MYSQL_USER", "root")
    MYSQL_PASSWORD = os.environ.get("MYSQL_PASSWORD", "")
    MYSQL_DB = os.environ.get("MYSQL_DB", "tts")

    # 构建 MySQL 连接字符串 - 对密码进行URL编码
    SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{MYSQL_USER}:{quote_plus(MYSQL_PASSWORD)}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DB}"

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_recycle": 300, "pool_pre_ping": True}

    # 微信支付配置
    WECHAT_APPID = os.environ.get("WECHAT_APPID", "your-wechat-appid")
    WECHAT_MCHID = os.environ.get("WECHAT_MCHID", "your-wechat-mchid")
    WECHAT_API_KEY = os.environ.get("WECHAT_API_KEY", "your-wechat-api-key")

    # 价格配置
    PRICE_PER_CHAR = 0.10
    MINIMUM_COST = 1.00
