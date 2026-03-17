from datetime import datetime

from flask import Blueprint, flash, redirect, render_template, request, url_for

from . import db
from .models import Booking

bp = Blueprint("bookings", __name__)


@bp.route("/")
def index():
    search = request.args.get("q", "").strip()

    query = Booking.query.order_by(Booking.show_date.asc(), Booking.show_time.asc())
    if search:
        query = query.filter(
            Booking.movie_title.ilike(f"%{search}%")
            | Booking.customer_name.ilike(f"%{search}%")
            | Booking.seat_number.ilike(f"%{search}%")
        )

    bookings = query.all()
    return render_template("index.html", bookings=bookings, search=search)


@bp.route("/bookings/new", methods=["GET", "POST"])
def create_booking():
    if request.method == "POST":
        form = request.form

        try:
            show_date = datetime.strptime(form.get("show_date", ""), "%Y-%m-%d").date()
            tickets = int(form.get("tickets", "1"))
        except ValueError:
            flash("Please provide a valid date and ticket count.", "error")
            return render_template("create_booking.html", form_data=form)

        required_fields = [
            form.get("movie_title", "").strip(),
            form.get("customer_name", "").strip(),
            form.get("show_time", "").strip(),
            form.get("seat_number", "").strip(),
        ]

        if not all(required_fields) or tickets < 1:
            flash("All fields are required, and tickets must be at least 1.", "error")
            return render_template("create_booking.html", form_data=form)

        booking = Booking(
            movie_title=form.get("movie_title", "").strip(),
            customer_name=form.get("customer_name", "").strip(),
            show_date=show_date,
            show_time=form.get("show_time", "").strip(),
            seat_number=form.get("seat_number", "").strip().upper(),
            tickets=tickets,
        )

        db.session.add(booking)
        db.session.commit()
        flash("Booking created successfully.", "success")
        return redirect(url_for("bookings.index"))

    return render_template("create_booking.html", form_data={})


@bp.route("/bookings/<int:booking_id>")
def view_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    return render_template("view_booking.html", booking=booking)


@bp.route("/bookings/<int:booking_id>/edit", methods=["GET", "POST"])
def edit_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)

    if request.method == "POST":
        form = request.form

        try:
            booking.show_date = datetime.strptime(form.get("show_date", ""), "%Y-%m-%d").date()
            booking.tickets = int(form.get("tickets", "1"))
        except ValueError:
            flash("Please provide a valid date and ticket count.", "error")
            return render_template("edit_booking.html", booking=booking)

        booking.movie_title = form.get("movie_title", "").strip()
        booking.customer_name = form.get("customer_name", "").strip()
        booking.show_time = form.get("show_time", "").strip()
        booking.seat_number = form.get("seat_number", "").strip().upper()

        if (
            not booking.movie_title
            or not booking.customer_name
            or not booking.show_time
            or not booking.seat_number
            or booking.tickets < 1
        ):
            flash("All fields are required, and tickets must be at least 1.", "error")
            return render_template("edit_booking.html", booking=booking)

        db.session.commit()
        flash("Booking updated successfully.", "success")
        return redirect(url_for("bookings.view_booking", booking_id=booking.id))

    return render_template("edit_booking.html", booking=booking)


@bp.route("/bookings/<int:booking_id>/delete", methods=["POST"])
def delete_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    db.session.delete(booking)
    db.session.commit()
    flash("Booking deleted.", "success")
    return redirect(url_for("bookings.index"))
