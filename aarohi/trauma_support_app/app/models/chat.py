"""Chat models for encrypted 1:1 conversations."""
from datetime import datetime
from app import db


class ChatSession(db.Model):
    __tablename__ = 'chat_sessions'

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('users.id'),
        nullable=False
    )

    psychologist_id = db.Column(
        db.Integer,
        db.ForeignKey('users.id'),
        nullable=False
    )

    trauma_submission_id = db.Column(
        db.Integer,
        db.ForeignKey('trauma_submissions.id'),
        nullable=True
    )

    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Explicit relationships (NO duplicate backrefs elsewhere)
    user = db.relationship(
        'User',
        foreign_keys=[user_id],
        backref=db.backref('user_chat_sessions', lazy='dynamic')
    )

    psychologist = db.relationship(
        'User',
        foreign_keys=[psychologist_id],
        backref=db.backref('psychologist_chat_sessions', lazy='dynamic')
    )

    messages = db.relationship(
        'ChatMessage',
        backref='session',
        lazy='dynamic',
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f'<ChatSession {self.id}>'




class ChatMessage(db.Model):
    """Individual chat message (encrypted)."""
    __tablename__ = 'chat_messages'

    id = db.Column(db.Integer, primary_key=True)

    session_id = db.Column(
        db.Integer,
        db.ForeignKey('chat_sessions.id'),
        nullable=False
    )

    sender_id = db.Column(
        db.Integer,
        db.ForeignKey('users.id'),
        nullable=False
    )

    content_encrypted = db.Column(db.Text, nullable=False)
    is_voice = db.Column(db.Boolean, default=False)
    voice_url = db.Column(db.String(500), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Explicit sender relationship
    sender = db.relationship(
        'User',
        foreign_keys=[sender_id],
        backref=db.backref('sent_messages', lazy='dynamic')
    )

    def __repr__(self):
        return f'<ChatMessage {self.id}>'