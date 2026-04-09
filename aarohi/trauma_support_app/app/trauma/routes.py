"""Trauma sharing routes - anonymous submission, dashboard."""
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from app import db
from app.models.trauma import TraumaSubmission
from app.auth.utils import encrypt_text, login_required

trauma_bp = Blueprint('trauma', __name__)


@trauma_bp.route('/submit', methods=['GET', 'POST'])
@login_required
def submit():
    """Anonymous or identified trauma submission."""
    if request.method == 'POST':
        content = request.form.get('content', '').strip()
        is_anonymous = request.form.get('anonymous', 'on') == 'on'
        user_id = session.get('user_id')
        if not content or not user_id:
            flash('Please share what you feel comfortable sharing.')
            return redirect(url_for('trauma.submit'))
        encrypted = encrypt_text(content)
        submission = TraumaSubmission(
            user_id=user_id,
            content_encrypted=encrypted,
            is_anonymous=is_anonymous,
            status='pending'
        )
        db.session.add(submission)
        db.session.commit()
        flash('Thank you for sharing. A psychologist will connect with you soon.')
        return redirect(url_for('trauma.dashboard'))
    return render_template('trauma/submit.html')


@trauma_bp.route('/dashboard')
@login_required
def dashboard():
    """User dashboard - view submissions and chat sessions."""
    from app.models.user import User
    from app.models.chat import ChatSession
    user_id = session.get('user_id')
    user = User.query.get(user_id)
    submissions = TraumaSubmission.query.filter_by(user_id=user_id).order_by(
        TraumaSubmission.created_at.desc()
    ).all()
    chats = ChatSession.query.filter_by(user_id=user_id, is_active=True).all()
    return render_template('trauma/dashboard.html', user=user, submissions=submissions, chats=chats)
