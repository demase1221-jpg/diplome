from flask import Blueprint
from flask import render_template

from flask_login import login_required
from flask_login import current_user

from models.user import User
from models.qr_code import QRCode
from models.scan import Scan


admin_bp = Blueprint("admin", __name__)


@admin_bp.route("/admin")
@login_required
def admin_panel():

    if not current_user.is_admin:
        return "Нет доступа"

    users = User.query.all()
    qr_codes = QRCode.query.all()
    scans = Scan.query.all()

    return render_template(
        "admin.html",
        users=users,
        qr_codes=qr_codes,
        scans=scans
    )