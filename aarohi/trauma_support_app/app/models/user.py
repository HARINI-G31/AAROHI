"""User model with support for anonymous mode."""
from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from app import db


class User(UserMixin, db.Model):
    """User model - supports both registered and anonymous users."""
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=True)
    password_hash = db.Column(db.String(256), nullable=True)
    is_anonymous = db.Column(db.Boolean, default=False)
    is_psychologist = db.Column(db.Boolean, default=False)
    display_name = db.Column(db.String(100), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_seen = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships (NO chat_sessions here!)
    trauma_submissions = db.relationship(
        'TraumaSubmission',
        backref='user',
        lazy='dynamic',
        foreign_keys='TraumaSubmission.user_id'
    )

    bookings = db.relationship(
        'Booking',
        backref='user',
        lazy='dynamic',
        foreign_keys='Booking.user_id'
    )

    speaker_bookings = db.relationship(
        'SpeakerBooking',
        backref='user',
        lazy='dynamic',
        foreign_keys='SpeakerBooking.user_id'
    )

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        if self.is_anonymous:
            return f'<User Anonymous #{self.id}>'
        return f'<User {self.email}>'