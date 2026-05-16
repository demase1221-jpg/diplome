from flask import Blueprint
from flask import redirect
from flask import render_template
from flask import request

from flask_login import login_required
from flask_login import current_user

from extensions import db

from models.qr_code import QRCode
from models.scan import Scan

from services.analytics_service import save_scan


analytics_bp = Blueprint("analytics", __name__)


@analytics_bp.route("/r/<short_code>")
def redirect_qr(short_code):

    qr = QRCode.query.filter_by(short_code=short_code).first()

    if not qr:
        return "QR not found"

    qr.scans += 1

    db.session.commit()

    city = "Unknown"

    user_agent = request.user_agent.string

    save_scan(qr.id, city, user_agent)

    return redirect(qr.original_url)


@analytics_bp.route("/stats/<int:qr_id>")
@login_required
def stats(qr_id):

    qr = QRCode.query.get_or_404(qr_id)

    if qr.user_id != current_user.id:
        return "Нет доступа"

    scans = Scan.query.filter_by(qr_id=qr.id).all()

    return render_template(
        "stats.html",
        qr=qr,
        scans=scans
    )