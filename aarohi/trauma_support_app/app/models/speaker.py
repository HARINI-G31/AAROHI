"""Motivational speaker models."""
from datetime import datetime
from app import db


class Speaker(db.Model):
    __tablename__ = 'speakers'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    topic = db.Column(db.String(200), nullable=True)
    bio = db.Column(db.Text, nullable=True)
    price_inr = db.Column(db.Integer, nullable=True)  # per ticket/session (demo)
    is_online = db.Column(db.Boolean, default=True)
    webinar_link = db.Column(db.String(500), nullable=True)  # future integration
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Speaker {self.name}>'


class SpeakerBooking(db.Model):
    __tablename__ = 'speaker_bookings'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    speaker_id = db.Column(db.Integer, db.ForeignKey('speakers.id'), nullable=False)
    tickets = db.Column(db.Integer, default=1)
    session_details = db.Column(db.String(300), nullable=True)  # demo text
    status = db.Column(db.String(20), default='confirmed')  # confirmed/cancelled
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    speaker = db.relationship('Speaker', backref='bookings', foreign_keys=[speaker_id])

    def __repr__(self):
        return f'<SpeakerBooking {self.id}>'

