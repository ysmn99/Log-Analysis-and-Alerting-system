"""Start the app:  py main.py   (run from the project folder)"""
import tkinter as tk
from database.connection import init_db
from database.alerts import ensure_default_alert_rule
from core.auth import seed_default_users
from gui.login_frame import LoginFrame
from gui.main_window import MainWindow


def main():
    init_db()                     # create the tables if the database is new
    ensure_default_alert_rule()   # starter alert rule
    seed_default_users()          # admin + analyst test accounts on the first start

    root = tk.Tk()
    root.title("Log Analyzer")
    root.geometry("1000x600")

    def show_main_window(user):
        login_frame.destroy()
        MainWindow(root, user).pack(fill="both", expand=True)

    login_frame = LoginFrame(root, show_main_window)
    login_frame.pack(expand=True)
    root.mainloop()


if __name__ == "__main__":
    main()
