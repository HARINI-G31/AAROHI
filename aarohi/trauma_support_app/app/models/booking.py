"""Booking model for psychologist sessions."""
from datetime import datetime
from app import db


class Booking(db.Model):
    """Session booking between user and psychologist."""
    __tablename__ = 'bookings'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    psychologist_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    session_datetime = db.Column(db.DateTime, nullable=False)
    status = db.Column(db.String(20), default='scheduled')  # scheduled, completed, cancelled
    notes = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Booking {self.id}>'
