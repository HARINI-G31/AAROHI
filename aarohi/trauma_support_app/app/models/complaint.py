"""Anonymous complaint model."""
from datetime import datetime
from app import db


class Complaint(db.Model):
    """Anonymous complaint - harassment, assault, domestic violence."""
    __tablename__ = 'complaints'

    CATEGORIES = {
        'harassment': 'Harassment',
        'assault': 'Assault',
        'domestic_violence': 'Domestic Violence',
    }

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)  # Null = fully anonymous
    category = db.Column(db.String(50), nullable=False)
    description_encrypted = db.Column(db.Text, nullable=False)
    evidence_path = db.Column(db.String(500), nullable=True)
    status = db.Column(db.String(20), default='submitted')  # submitted, forwarded
    forward_to = db.Column(db.String(200), nullable=True)  # Future: NGO name
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Complaint {self.id} [{self.category}]>'
