from datetime import datetime

from extensions import db


class Scan(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    country = db.Column(
        db.String(120)
    )

    city = db.Column(
        db.String(120)
    )

    scanned_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    qr_id = db.Column(
        db.Integer,
        db.ForeignKey("qr_code.id")
    )