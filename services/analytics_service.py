from models.scan import Scan

from extensions import db


def save_scan(qr_id, city, user_agent):

    scan = Scan(
        qr_id=qr_id,
        city=city,
        user_agent=user_agent
    )

    db.session.add(scan)
    db.session.commit()