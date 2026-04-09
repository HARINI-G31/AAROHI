"""Authentication routes - registration, login, OTP, anonymous mode, panic exit."""
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from app import db
from app.models.user import User
from app.auth.utils import generate_otp, store_otp, verify_otp

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Login or start anonymous session."""
    if request.method == 'POST':
        action = request.form.get('action', 'login')
        
        if action == 'anonymous':
            # Create anonymous user
            user = User(is_anonymous=True)
            db.session.add(user)
            db.session.commit()
            session['user_id'] = user.id
            session['anonymous_id'] = user.id
            session['is_anonymous'] = True
            session.permanent = False
            return redirect(url_for('trauma.submit'))
        
        if action == 'login':
            email = request.form.get('email', '').strip()
            password = request.form.get('password', '')
            user = User.query.filter_by(email=email, is_anonymous=False).first()
            if user and user.check_password(password):
                session['user_id'] = user.id
                session['is_anonymous'] = False
                session.permanent = True
                return redirect(url_for('trauma.dashboard'))
            flash('Invalid email or password.')
            return redirect(url_for('auth.login'))
        
        if action == 'otp_request':
            email = request.form.get('email', '').strip()
            if not email:
                flash('Please enter your email.')
                return redirect(url_for('auth.login'))
            user = User.query.filter_by(email=email, is_anonymous=False).first()
            if not user:
                flash('No account found. Please register first.')
                return redirect(url_for('auth.register'))
            otp = generate_otp(6)
            store_otp(email, otp)
            # In production: send OTP via email (e.g. SendGrid, Mailgun)
            flash(f'OTP sent to {email}. For demo: OTP is {otp}')
            return render_template('auth/otp_verify.html', email=email)
    
    return render_template('auth/login.html')


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """User registration with email."""
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        if not email or not password:
            flash('Email and password are required.')
            return redirect(url_for('auth.register'))
        if User.query.filter_by(email=email).first():
            flash('Email already registered.')
            return redirect(url_for('auth.register'))
        user = User(email=email, is_anonymous=False)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        flash('Registration successful. Please log in.')
        return redirect(url_for('auth.login'))
    return render_template('auth/register.html')


@auth_bp.route('/otp-verify', methods=['POST'])
def otp_verify():
    """Verify OTP and log in."""
    email = request.form.get('email', '').strip()
    otp = request.form.get('otp', '')
    if verify_otp(email, otp):
        user = User.query.filter_by(email=email).first()
        if user:
            session['user_id'] = user.id
            session['is_anonymous'] = False
            return redirect(url_for('trauma.dashboard'))
    flash('Invalid or expired OTP.')
    return redirect(url_for('auth.login'))


@auth_bp.route('/panic-exit', methods=['GET', 'POST'])
def panic_exit():
    """Panic button - quickly close/redirect to safe page."""
    session.clear()
    return redirect('https://www.google.com')  # Safe external redirect


@auth_bp.route('/logout')
def logout():
    """Normal logout."""
    session.clear()
    return redirect(url_for('auth.login'))
