from core.security import create_password_record, verify_password
from database import insert_user
from datetime import datetime

def create_user(user_name, password, role):
    password_salt, = create_password_record(password)
