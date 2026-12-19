from core import security
from database import users
from datetime import datetime

def create_user(user_name, password, role):
    password, salt = security.create_password_record(password)
    time_stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    users.insert_user(user_name, password, salt, role, time_stamp)
