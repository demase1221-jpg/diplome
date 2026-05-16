import os
import uuid
import socket
import requests

from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect

from flask_login import login_required
from flask_login import current_user

from extensions import db

from models.qr_code import QRCode
from models.scan import Scan

from services.qr_generator import generate_qr


qr_bp = Blueprint("qr", __name__)


def get_local_ip():

    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    try:

        s.connect(("8.8.8.8", 80))

        ip = s.getsockname()[0]

    except Exception:

        ip = "127.0.0.1"

    finally:

        s.close()

    return ip


@qr_bp.route("/dashboard")
@login_required
def dashboard():

    qr_codes = QRCode.query.filter_by(
        user_id=current_user.id
    ).all()

    return render_template(
        "dashboard.html",
        qr_codes=qr_codes
    )


@qr_bp.route("/create_qr", methods=["GET", "POST"])
@login_required
def create_qr():

    if request.method == "POST":

        url = request.form.get("url")

        short_code = str(uuid.uuid4())[:8]

        filename = f"{short_code}.png"

        local_ip = get_local_ip()

        qr_link = (
            f"http://{local_ip}:5000/qr/{short_code}"
        )

        generate_qr(
            qr_link,
            filename
        )

        qr = QRCode(
            original_url=url,
            short_code=short_code,
            qr_image=filename,
            scans=0,
            user_id=current_user.id
        )

        db.session.add(qr)

        db.session.commit()

        return redirect("/dashboard")

    return render_template("create_qr.html")


@qr_bp.route("/qr/<short_code>")
def open_qr(short_code):

    qr = QRCode.query.filter_by(
        short_code=short_code
    ).first_or_404()

    qr.scans += 1

    ip_address = request.remote_addr

    country = "Unknown"

    city = "Unknown"

    try:

        response = requests.get(
            f"http://ip-api.com/json/{ip_address}"
        )

        data = response.json()

        country = data.get(
            "country",
            "Unknown"
        )

        city = data.get(
            "city",
            "Unknown"
        )

    except Exception:
        pass

    scan = Scan(
        country=country,
        city=city,
        qr_id=qr.id
    )

    db.session.add(scan)

    db.session.commit()

    return redirect(qr.original_url)


@qr_bp.route("/stats/<int:qr_id>")
@login_required
def qr_stats(qr_id):

    qr = QRCode.query.get_or_404(qr_id)

    if qr.user_id != current_user.id:
        return redirect("/dashboard")

    scans = Scan.query.filter_by(
        qr_id=qr.id
    ).order_by(
        Scan.scanned_at.desc()
    ).all()

    return render_template(
        "stats.html",
        qr=qr,
        scans=scans
    )


@qr_bp.route("/delete_qr/<int:qr_id>")
@login_required
def delete_qr(qr_id):

    qr = QRCode.query.get_or_404(qr_id)

    if qr.user_id != current_user.id:
        return redirect("/dashboard")

    image_path = os.path.join(
        "static",
        "qr",
        "generated",
        qr.qr_image
    )

    if os.path.exists(image_path):
        os.remove(image_path)

    db.session.delete(qr)

    db.session.commit()

    return redirect("/dashboard")