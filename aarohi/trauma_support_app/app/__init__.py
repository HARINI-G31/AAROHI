"""Trauma Support App - Secure mental health support platform."""
from flask import Flask, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_socketio import SocketIO

db = SQLAlchemy()
login_manager = LoginManager()
socketio = SocketIO()


def create_app(config_name='default'):
    """Application factory."""
    flask_app = Flask(__name__, template_folder='templates', static_folder='static')
    
    from app.config import config
    flask_app.config.from_object(config[config_name])
    
    db.init_app(flask_app)
    login_manager.init_app(flask_app)
    socketio.init_app(flask_app, cors_allowed_origins="*")
    
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    
    from app.models.user import User
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Register blueprints
    from app.auth.routes import auth_bp
    from app.trauma.routes import trauma_bp
    from app.booking.routes import booking_bp
    from app.chat.routes import chat_bp
    from app.complaint.routes import complaint_bp
    
    flask_app.register_blueprint(auth_bp, url_prefix='/auth')
    flask_app.register_blueprint(trauma_bp, url_prefix='/trauma')
    flask_app.register_blueprint(booking_bp, url_prefix='/booking')
    flask_app.register_blueprint(chat_bp, url_prefix='/chat')
    flask_app.register_blueprint(complaint_bp, url_prefix='/complaint')
    
    # Import Socket.IO events
    import app.chat.events  # noqa: F401
    
    @flask_app.route('/')
    def index():
        return redirect(url_for('auth.login'))
    
    with flask_app.app_context():
        import app.models  # noqa: F401 - ensure all models registered
        db.create_all()
    
    return flask_app
