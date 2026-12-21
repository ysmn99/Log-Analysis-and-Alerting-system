"""Admin-only tab: create users and see the existing ones."""
import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
from core.auth import create_user
from database.users import get_all_users


class UsersFrame(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        form = ttk.Frame(self)
        form.pack(fill="x", padx=8, pady=8)
        ttk.Label(form, text="Username:").pack(side="left")
        self.name = tk.StringVar()
        ttk.Entry(form, textvariable=self.name, width=14).pack(side="left", padx=4)
        ttk.Label(form, text="Password:").pack(side="left")
        self.password = tk.StringVar()
        ttk.Entry(form, textvariable=self.password, show="*", width=14).pack(side="left", padx=4)
        self.role = tk.StringVar(value="analyst")
        ttk.Combobox(form, textvariable=self.role, values=["admin", "analyst"],
                     state="readonly", width=9).pack(side="left", padx=4)
        ttk.Button(form, text="Create user", command=self.create).pack(side="left", padx=4)

        self.table = ttk.Treeview(self, columns=("name", "role", "created"), show="headings")
        self.table.heading("name", text="Username")
        self.table.heading("role", text="Role")
        self.table.heading("created", text="Created at")
        self.table.pack(fill="both", expand=True, padx=8, pady=4)

        self.refresh()

    def refresh(self):
        for item in self.table.get_children():
            self.table.delete(item)
        for u in get_all_users():
            self.table.insert("", "end", values=(u["user_name"], u["roles"], u["created_at"]))

    def create(self):
        name = self.name.get().strip()
        if not name:
            messagebox.showwarning("Missing info", "Type a username.")
            return
        try:
            create_user(name, self.password.get(), self.role.get())
        except ValueError as error:                 # password too short
            messagebox.showerror("Cannot create user", str(error))
            return
        except sqlite3.IntegrityError:              # user_name is UNIQUE in the table
            messagebox.showerror("Cannot create user", "That username is already taken.")
            return
        self.name.set("")
        self.password.set("")
        self.refresh()
