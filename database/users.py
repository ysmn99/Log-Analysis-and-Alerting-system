import sqlite3
from database.connection import get_connection

def any_users_exist():
    conn = get_connection()
    found = conn.execute("SELECT EXISTS(SELECT 1 FROM users)").fetchone()[0] 
    #SELECT 1 -> for every row in users return 1, [0] makes us get only for first row
    conn.close()
    return found == 1

def insert_user(user_name, password_hash, password_salt, roles, created_at):
    conn = get_connection()
    command = "INSERT INTO users(user_name, password_hash, password_salt, roles, created_at) VALUES (?, ?, ?, ?, ?)"
    conn.execute(command, (user_name, password_hash, password_salt, roles, created_at))
    conn.commit()
    conn.close()

def get_user_by_name(user_name):
    conn = get_connection()
    command = "SELECT * FROM users WHERE user_name = ?"
    row = conn.execute(command,(user_name,)).fetchone()
    conn.close()
    return row


   
