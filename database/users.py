"""SQL for the users table."""
from database.connection import get_connection


def any_users_exist():
    conn = get_connection()
    # SELECT EXISTS(...) gives 1 if the inner query finds any row, else 0
    found = conn.execute("SELECT EXISTS(SELECT 1 FROM users)").fetchone()[0]
    conn.close()
    return found == 1


def insert_user(user_name, password_hash, password_salt, roles, created_at):
    conn = get_connection()
    command = ("INSERT INTO users(user_name, password_hash, password_salt, roles, created_at) "
               "VALUES (?, ?, ?, ?, ?)")
    try:
        conn.execute(command, (user_name, password_hash, password_salt, roles, created_at))
        conn.commit()
    finally:
        # runs even when the insert fails (e.g. duplicate user_name), so the
        # connection never stays open and locks the database for the next write
        conn.close()


def get_user_by_name(user_name):
    conn = get_connection()
    row = conn.execute("SELECT * FROM users WHERE user_name = ?", (user_name,)).fetchone()
    conn.close()
    return row


def get_all_users():
    """For the admin's Users tab. The password hash and salt are not selected."""
    conn = get_connection()
    rows = conn.execute("SELECT user_id, user_name, roles, created_at FROM users ORDER BY user_id").fetchall()
    conn.close()
    return rows
