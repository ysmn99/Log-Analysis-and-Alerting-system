"""Login screen. On success it calls on_success(user_row) and main.py opens the main window."""
import tkinter as tk
from tkinter import ttk
from core.auth import login


class LoginFrame(ttk.Frame):
    def __init__(self, parent, on_success):
        super().__init__(parent)
        self.on_success = on_success

        ttk.Label(self, text="Log Analyzer", font=("Segoe UI", 18, "bold")).grid(
            row=0, column=0, columnspan=2, pady=(0, 16))

        ttk.Label(self, text="Username").grid(row=1, column=0, sticky="e", padx=4, pady=4)
        self.user_name = tk.StringVar()
        name_entry = ttk.Entry(self, textvariable=self.user_name, width=24)
        name_entry.grid(row=1, column=1, pady=4)

        ttk.Label(self, text="Password").grid(row=2, column=0, sticky="e", padx=4, pady=4)
        self.password = tk.StringVar()
        password_entry = ttk.Entry(self, textvariable=self.password, show="*", width=24)
        password_entry.grid(row=2, column=1, pady=4)

        self.message = ttk.Label(self, text="", foreground="red")
        self.message.grid(row=3, column=0, columnspan=2)

        ttk.Button(self, text="Log in", command=self.try_login).grid(row=4, column=0, columnspan=2, pady=8)

        # pressing Enter in either box also logs in
        name_entry.bind("<Return>", lambda event: self.try_login())
        password_entry.bind("<Return>", lambda event: self.try_login())
        name_entry.focus()

    def try_login(self):
        user = login(self.user_name.get().strip(), self.password.get())
        if user is None:
            self.message.config(text="Wrong username or password")
            self.password.set("")
            return
        self.on_success(user)
