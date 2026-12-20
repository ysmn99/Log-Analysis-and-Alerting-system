from core import security
from database import users
from datetime import datetime

def create_user(user_name, password_hash, role):
    allowed = len(password_hash) > 7
    if allowed:
        password_hash, salt = security.create_password_record(password_hash)
        time_stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        users.insert_user(user_name, password_hash, salt, role, time_stamp)
    else:
        raise ValueError("Password must be at least 8 characters")