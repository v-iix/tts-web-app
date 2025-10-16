"""Waitress 生产环境启动脚本"""

import os
import logging
from logging.handlers import RotatingFileHandler
from waitress import serve
from app import app


def setup_logging():
    """配置生产环境日志"""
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

    root_logger = logging.getLogger()
    root_logger.addHandler(file_handler)
    root_logger.setLevel(logging.INFO)

    # 控制台日志处理器
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))

    # 配置应用日志
    app.logger.addHandler(file_handler)
    app.logger.addHandler(console_handler)
    app.logger.setLevel(logging.INFO)

    # 设置Waitress日志
    logger = logging.getLogger("waitress")
    logger.addHandler(file_handler)
    logger.setLevel(logging.INFO)


def main():
    """主启动函数"""
    # 配置日志
    setup_logging()

    # 启动参数
    # 从环境变量中获取主机地址，如果不存在则使用默认值
    host = os.environ.get("HOST", "192.168.6.3")

    # 从环境变量中获取端口号，如果不存在则使用默认值
    port = int(os.environ.get("PORT", 8000))

    # 从环境变量中获取线程数，如果不存在则使用默认值
    threads = int(os.environ.get("WAITRESS_THREADS", 10))

    app.logger.info(f"Starting TTS application on {host}:{port}")
    app.logger.info(f"Waitress configuration: {threads} threads")

    # 使用Waitress启动应用
    serve(
        # 应用实例,将 Flask 应用传递给 waitress.serve 函数，启动 Web 服务器并处理请求。
        app,
        # 主机地址
        host=host,
        # 端口号
        port=port,
        # 设置服务器的线程数，默认为 4。
        threads=threads,
        # 设置连接超时（秒），如果在这个时间内没有数据传输，连接将会被关闭。
        channel_timeout=60,
        # 配置 SSL 上下文，用于启用 HTTPS。
        # ssl_context=("ssl/cert.pem", "ssl/key.pem"),
        # 指定服务器的 URL 协议（http 或 https），默认为 http。
        url_scheme="https",
    )


if __name__ == "__main__":
    main()
