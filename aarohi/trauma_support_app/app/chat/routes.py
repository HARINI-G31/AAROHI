"""Chat routes - 1:1 encrypted chat with psychologist."""
from flask import Blueprint, render_template, request, redirect, url_for, session, jsonify
from app import db
from app.models.chat import ChatSession, ChatMessage
from app.auth.utils import encrypt_text, decrypt_text, login_required

chat_bp = Blueprint('chat', __name__)


@chat_bp.route('/<int:session_id>')
@login_required
def room(session_id):
    """Chat room view."""
    user_id = session.get('user_id')
    chat_session = ChatSession.query.get_or_404(session_id)
    if chat_session.user_id != user_id and chat_session.psychologist_id != user_id:
        return redirect(url_for('trauma.dashboard'))
    return render_template('chat/room.html', chat_session=chat_session, user_id=user_id)


@chat_bp.route('/start/<int:trauma_id>', methods=['POST'])
@login_required
def start_session(trauma_id):
    """Start a chat session for a trauma submission."""
    from app.models.trauma import TraumaSubmission
    user_id = session.get('user_id')
    submission = TraumaSubmission.query.get_or_404(trauma_id)
    if submission.user_id != user_id:
        return redirect(url_for('trauma.dashboard'))
    existing = ChatSession.query.filter_by(
        trauma_submission_id=trauma_id, is_active=True
    ).first()
    if existing:
        return redirect(url_for('chat.room', session_id=existing.id))
    submission.status = 'connected'
    # Assign psychologist (in real app: match from available pool)
    from app.models.user import User
    psych = User.query.filter_by(is_psychologist=True).first()
    if not psych:
        return redirect(url_for('trauma.dashboard'))
    chat = ChatSession(
        user_id=user_id,
        psychologist_id=psych.id,
        trauma_submission_id=trauma_id
    )
    db.session.add(chat)
    db.session.commit()
    return redirect(url_for('chat.room', session_id=chat.id))


@chat_bp.route('/api/messages/<int:session_id>')
@login_required
def get_messages(session_id):
    """API: get messages for chat (decrypted)."""
    user_id = session.get('user_id')
    chat = ChatSession.query.get_or_404(session_id)
    if chat.user_id != user_id and chat.psychologist_id != user_id:
        return jsonify([]), 403
    messages = ChatMessage.query.filter_by(session_id=session_id).order_by(ChatMessage.created_at).all()
    return jsonify([{
        'id': m.id,
        'content': decrypt_text(m.content_encrypted),
        'sender_id': m.sender_id,
        'is_voice': m.is_voice,
        'created_at': m.created_at.isoformat()
    } for m in messages])
