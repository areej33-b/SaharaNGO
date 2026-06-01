import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'a-very-secret-key-saharango'
    # Use MySQL for XAMPP
    # Format: mysql+pymysql://username:password@localhost/db_name
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'mysql+pymysql://root:@localhost/saharango3'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
