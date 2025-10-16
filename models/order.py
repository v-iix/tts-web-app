from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Order(db.Model):
    id = db.Column(db.String(20), primary_key=True)
    text = db.Column(db.Text, nullable=False)
    voice_type = db.Column(db.String(20), default="female1")
    speed = db.Column(db.Float, default=1.0)
    pitch = db.Column(db.Float, default=1.0)
    cost = db.Column(db.Float, nullable=False)
    status = db.Column(
        db.String(20), default="pending"
    )  # pending, paid, completed, failed, expired
    created_at = db.Column(db.DateTime, nullable=False)
    paid_at = db.Column(db.DateTime)
    completed_at = db.Column(db.DateTime)
    expires_at = db.Column(db.DateTime, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "text": self.text[:100] + "..." if len(self.text) > 100 else self.text,
            "voice_type": self.voice_type,
            "speed": self.speed,
            "pitch": self.pitch,
            "cost": self.cost,
            "status": self.status,
            "created_at": self.created_at.isoformat(),
            "paid_at": self.paid_at.isoformat() if self.paid_at else None,
            "completed_at": (
                self.completed_at.isoformat() if self.completed_at else None
            ),
            "expires_at": self.expires_at.isoformat(),
        }
