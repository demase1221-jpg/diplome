from datetime import datetime

from extensions import db


class QRCode(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    original_url = db.Column(
        db.String(500),
        nullable=False
    )

    short_code = db.Column(
        db.String(20),
        unique=True
    )

    qr_image = db.Column(
        db.String(255)
    )

    scans = db.Column(
        db.Integer,
        default=0
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id")
    )

    scan_logs = db.relationship(
        "Scan",
        backref="qr_code",
        lazy=True,
        cascade="all, delete"
    )