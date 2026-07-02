from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

db = SQLAlchemy()

login_manager = LoginManager()
login_manager.login_view = "auth.login"


def create_app():
    app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="static"
    )
    print(app.template_folder)

    app.config.from_object("config.Config")

    db.init_app(app)
    login_manager.init_app(app)

    from .auth.routes import auth
    from .main.routes import main
    from .posts.routes import posts
    from .comments.routes import comments

    app.register_blueprint(auth, url_prefix="/auth")
    app.register_blueprint(main)
    app.register_blueprint(posts, url_prefix="/posts")
    app.register_blueprint(comments, url_prefix="/comments")

    return app