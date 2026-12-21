import tkinter as tk
from tkinter import ttk, messagebox
from database.connection import init_db
from database.alerts import ensure_default_alert_rule
from database.users import get_user_by_name
from core.auth import create_user, login

root = tk.Tk()