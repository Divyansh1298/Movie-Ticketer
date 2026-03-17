from datetime import datetime

from . import db


class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    movie_title = db.Column(db.String(120), nullable=False)
    customer_name = db.Column(db.String(120), nullable=False)
    show_date = db.Column(db.Date, nullable=False)
    show_time = db.Column(db.String(20), nullable=False)
    seat_number = db.Column(db.String(20), nullable=False)
    tickets = db.Column(db.Integer, nullable=False, default=1)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f"<Booking {self.id} - {self.movie_title}>"
