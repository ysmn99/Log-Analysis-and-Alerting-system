"""Creating users and logging in (hashing itself lives in core/security.py)."""
from core import security
from database import users
from datetime import datetime


def create_user(user_name, password, role):
    # check the length on the typed password BEFORE it is hashed
    if len(password) < 8:
        raise ValueError("Password must be at least 8 characters")
    password_hash, salt = security.create_password_record(password)
    time_stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    users.insert_user(user_name, password_hash, salt, role, time_stamp)


def login(user_name, password):
    """Return the user's row if the password is right, otherwise None.
    Unknown name and wrong password give the same answer on purpose."""
    user_row = users.get_user_by_name(user_name)
    if user_row is None:
        return None
    if security.verify_password(password, user_row["password_hash"], user_row["password_salt"]):
        return user_row
    return None


def seed_default_users():
    """First start only: create one test account per role (documented in the README)."""
    if users.any_users_exist():
        return
    create_user("admin", "admin12345", "admin")
    create_user("analyst", "analyst12345", "analyst")
