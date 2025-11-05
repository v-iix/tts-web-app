from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import uuid

db = SQLAlchemy()


class TTSOrder(db.Model):
    """TTS请求表 - 避免使用MySQL保留字'order'"""

    __tablename__ = "tts_orders"

    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    text = db.Column(db.Text, nullable=False)
    voice_type = db.Column(db.String(20), default="female")
    speed = db.Column(db.Float, default=1.0)
    pitch = db.Column(db.Float, default=1.0)
    status = db.Column(
        db.String(20), default="pending"
    )  # pending, paid, completed, failed, expired
    created_at = db.Column(db.DateTime, default=datetime.now, nullable=False)
    paid_at = db.Column(db.DateTime)
    completed_at = db.Column(db.DateTime)
    expires_at = db.Column(db.DateTime, nullable=False)
    client_ip = db.Column(db.String(45))  # 存储客户端IP地址

    def __init__(self, **kwargs):
        # 设置默认过期时间（创建后30分钟）
        if "expires_at" not in kwargs:
            kwargs["expires_at"] = datetime.now().replace(microsecond=0)  # 移除微秒部分
        super().__init__(**kwargs)

    def to_dict(self):
        return {
            "id": self.id,
            "text": self.text[:100] + "..." if len(self.text) > 100 else self.text,
            "voice_type": self.voice_type,
            "speed": self.speed,
            "pitch": self.pitch,
            "status": self.status,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "paid_at": self.paid_at.isoformat() if self.paid_at else None,
            "completed_at": (
                self.completed_at.isoformat() if self.completed_at else None
            ),
            "expires_at": self.expires_at.isoformat() if self.expires_at else None,
            "client_ip": self.client_ip,
        }
