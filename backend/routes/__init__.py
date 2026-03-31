from .chat import chat_bp
from .predict import predict_bp
from .upload import upload_bp
from .agent import agent_bp
from .user import user_bp
from .quotes import quotes_bp


def register_routes(app):
    app.register_blueprint(chat_bp, url_prefix="/api/chat")
    app.register_blueprint(predict_bp, url_prefix="/api/predict")
    app.register_blueprint(upload_bp, url_prefix="/api/upload")
    app.register_blueprint(agent_bp, url_prefix="/api/agent")
    app.register_blueprint(user_bp, url_prefix="/api/user")
    app.register_blueprint(quotes_bp, url_prefix="/api/quotes")