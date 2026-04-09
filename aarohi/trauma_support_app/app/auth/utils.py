"""Authentication utilities - OTP, encryption, security."""
import secrets
import string
from datetime import datetime, timedelta
from functools import wraps
from flask import session, redirect, url_for
from cryptography.fernet import Fernet
import base64
import hashlib
import os

# In-memory OTP store (use Redis in production)
_otp_store = {}


def generate_otp(length=6):
    """Generate a secure random OTP."""
    return ''.join(secrets.choice(string.digits) for _ in range(length))


def store_otp(email, otp):
    """Store OTP with expiry."""
    _otp_store[email] = {
        'otp': otp,
        'expires': datetime.utcnow() + timedelta(minutes=10)
    }


def verify_otp(email, otp):
    """Verify OTP and consume it."""
    if email not in _otp_store:
        return False
    data = _otp_store[email]
    if datetime.utcnow() > data['expires']:
        del _otp_store[email]
        return False
    if data['otp'] == otp:
        del _otp_store[email]
        return True
    return False


def get_encryption_key():
    """Get or create encryption key from secret."""
    key = os.environ.get('ENCRYPTION_KEY') or 'trauma-support-32-byte-secret-key!!'
    return base64.urlsafe_b64encode(hashlib.sha256(key.encode()).digest())


def encrypt_text(plaintext):
    """Encrypt sensitive text (chat, trauma content)."""
    if not plaintext:
        return ''
    f = Fernet(get_encryption_key())
    return f.encrypt(plaintext.encode()).decode()


def decrypt_text(ciphertext):
    """Decrypt sensitive text."""
    if not ciphertext:
        return ''
    try:
        f = Fernet(get_encryption_key())
        return f.decrypt(ciphertext.encode()).decode()
    except Exception:
        return ''


def login_required(f):
    """Require login, but allow anonymous users."""
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session and not session.get('anonymous_id'):
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated
