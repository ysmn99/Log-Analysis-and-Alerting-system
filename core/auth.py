from core import security
from database import users
from datetime import datetime

def create_user(user_name,password , role):
    allowed = len(password) > 7
    if allowed:
        password_hash, salt = security.create_password_record(password)
        time_stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        users.insert_user(user_name, password_hash, salt, role, time_stamp)
    else:
        raise ValueError("Password must be at least 8 characters")


def login(user_name, password):
    user_row = users.get_user_by_name(user_name)
    if user_row is None:
        return None
    verified = security.verify_password(password, user_row["password_hash"], user_row["password_salt"])
    if verified:
        return user_row
    else:
        return None
    
