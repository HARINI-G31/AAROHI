"""Trauma submission model."""
from datetime import datetime
from app import db


class TraumaSubmission(db.Model):
    """Anonymous or private trauma sharing submission."""
    __tablename__ = 'trauma_submissions'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    content_encrypted = db.Column(db.Text, nullable=False)  # Encrypted content
    is_anonymous = db.Column(db.Boolean, default=True)
    status = db.Column(db.String(20), default='pending')  # pending, in_review, connected
    psychologist_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f'<TraumaSubmission {self.id}>'
