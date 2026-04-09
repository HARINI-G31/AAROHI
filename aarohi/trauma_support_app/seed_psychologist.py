"""Seed a psychologist user for development. Run: python seed_psychologist.py"""
import os
os.environ.setdefault('FLASK_ENV', 'development')

from app import create_app, db
from app.models.user import User

app = create_app()
with app.app_context():
    psych = User.query.filter_by(is_psychologist=True).first()
    if not psych:
        psych = User(email='psych@aarohi.local', is_psychologist=True, display_name='Dr. Support')
        psych.set_password('psych123')
        db.session.add(psych)
        db.session.commit()
        print('Created psychologist: psych@aarohi.local / psych123')
    else:
        print('Psychologist already exists')
