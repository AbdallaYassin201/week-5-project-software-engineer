from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate as alembic
from flask_jwt_extended import JWTManager as JWT

db = SQLAlchemy()
migrate = alembic()
jwt = JWT()
