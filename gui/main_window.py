"""Main window: tabs for Events (with import), Alerts, Reports and (admin only) Users."""
import tkinter as tk
from tkinter import ttk
from gui.events_window import EventsFrame
from gui.import_frame import ImportFrame
from gui.alerts_frame import AlertsFrame
from gui.reports_frame import ReportsFrame
from gui.users_frame import UsersFrame


class MainWindow(ttk.Frame):
    def __init__(self, parent, user):
        super().__init__(parent)
        self.user = user

        header = ttk.Frame(self)
        header.pack(fill="x", padx=8, pady=6)
        ttk.Label(header, text=f"Logged in as {user['user_name']} ({user['roles']})").pack(side="left")

        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True)

        # Events tab = import bar on top, events table below
        events_tab = ttk.Frame(notebook)
        self.events = EventsFrame(events_tab)
        ImportFrame(events_tab, user["user_id"], self.refresh_all).pack(fill="x", pady=6)
        self.events.pack(fill="both", expand=True)
        notebook.add(events_tab, text="Events")

        self.alerts = AlertsFrame(notebook, user)
        notebook.add(self.alerts, text="Alerts")

        self.reports = ReportsFrame(notebook)
        notebook.add(self.reports, text="Reports")

        # role-based permission: only admins see the Users tab
        if user["roles"] == "admin":
            notebook.add(UsersFrame(notebook), text="Users")

    def refresh_all(self):
        """Called after an import so every screen shows the new data."""
        self.events.refresh()
        self.alerts.refresh()
        self.reports.refresh()
