import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'super-secret-key'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///app.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or 'jwt-secret-key'
    DEBUG = os.environ.get('FLASK_DEBUG') == 'True'
    TESTING = os.environ.get('FLASK_TESTING') == 'True'

    # PostgreSQL is used when DATABASE_URL is set in .env.
    # DATABASE_URL=postgresql://test:test000d@localhost:5432/hayya
