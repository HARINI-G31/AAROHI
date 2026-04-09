"""Socket.IO events for real-time chat."""
from flask_socketio import emit, join_room, leave_room
from flask import request, session
from app import socketio, db
from app.models.chat import ChatSession, ChatMessage
from app.auth.utils import encrypt_text


@socketio.on('connect')
def handle_connect():
    """Handle client connection."""
    emit('connected', {'status': 'ok'})


@socketio.on('join_chat')
def handle_join(data):
    """Join a chat room."""
    session_id = data.get('session_id')
    if session_id:
        room = f'chat_{session_id}'
        join_room(room)
        emit('joined', {'room': room}, room=room)


@socketio.on('send_message')
def handle_message(data):
    """Receive and broadcast encrypted message."""
    session_id = data.get('session_id')
    content = data.get('content', '').strip()
    is_voice = data.get('is_voice', False)
    voice_url = data.get('voice_url')
    user_id = session.get('user_id')
    
    if not session_id or not content or not user_id:
        emit('error', {'msg': 'Invalid message'})
        return
    
    chat = ChatSession.query.get(session_id)
    if not chat or (chat.user_id != user_id and chat.psychologist_id != user_id):
        emit('error', {'msg': 'Unauthorized'})
        return
    
    encrypted = encrypt_text(content)
    msg = ChatMessage(
        session_id=session_id,
        sender_id=user_id,
        content_encrypted=encrypted,
        is_voice=is_voice,
        voice_url=voice_url
    )
    db.session.add(msg)
    db.session.commit()
    
    room = f'chat_{session_id}'
    emit('new_message', {
        'id': msg.id,
        'content': content,
        'sender_id': user_id,
        'is_voice': is_voice,
        'voice_url': voice_url,
        'created_at': msg.created_at.isoformat()
    }, room=room)


@socketio.on('leave_chat')
def handle_leave(data):
    """Leave chat room."""
    session_id = data.get('session_id')
    if session_id:
        leave_room(f'chat_{session_id}')
