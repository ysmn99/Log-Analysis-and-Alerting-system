"""Alerts screen: list, resolve (both roles), delete (admin only)."""
import tkinter as tk
from tkinter import ttk, messagebox
from database.alerts import get_alerts, delete_alert
from core.alerts import resolve


class AlertsFrame(ttk.Frame):
    def __init__(self, parent, user):
        super().__init__(parent)
        self.user = user  # the logged-in user's row: has user_id and roles

        top = ttk.Frame(self)
        top.pack(fill="x", padx=8, pady=6)
        ttk.Button(top, text="Resolve selected", command=self.resolve_selected).pack(side="left")
        if user["roles"] == "admin":  # only admins get the Delete button
            ttk.Button(top, text="Delete selected", command=self.delete_selected).pack(side="left", padx=6)
        ttk.Button(top, text="Refresh", command=self.refresh).pack(side="right")

        columns = ("time", "ip", "rule", "severity", "status", "details")
        self.table = ttk.Treeview(self, columns=columns, show="headings")
        self.table.heading("time", text="Triggered at")
        self.table.heading("ip", text="Source IP")
        self.table.heading("rule", text="Rule")
        self.table.heading("severity", text="Severity")
        self.table.heading("status", text="Status")
        self.table.heading("details", text="Details")
        widths = {"time": 150, "ip": 110, "rule": 100, "severity": 70, "status": 70, "details": 300}
        for col, w in widths.items():
            self.table.column(col, width=w)
        self.table.pack(fill="both", expand=True)

        self.refresh()

    def refresh(self):
        for item in self.table.get_children():
            self.table.delete(item)
        for r in get_alerts():
            # iid = the alert's id, so we know which alert a selected row is
            self.table.insert("", "end", iid=str(r["alert_id"]),
                              values=(r["triggered_at"], r["source_ip"], r["rule_name"],
                                      r["severity"], r["alert_status"], r["details"]))

    def resolve_selected(self):
        selected = self.table.selection()
        if not selected:
            messagebox.showwarning("Nothing selected", "Click an alert first.")
            return
        if self.table.set(selected[0], "status") == "resolved":
            messagebox.showinfo("Already resolved", "This alert is already resolved.")
            return
        resolve(int(selected[0]), self.user["user_id"])
        self.refresh()

    def delete_selected(self):
        selected = self.table.selection()
        if not selected:
            messagebox.showwarning("Nothing selected", "Click an alert first.")
            return
        if messagebox.askyesno("Delete alert", "Delete this alert permanently?"):
            delete_alert(int(selected[0]))
            self.refresh()


if __name__ == "__main__":
    from database import users

    root = tk.Tk()
    root.title("Alerts test")
    root.geometry("1000x450")
    AlertsFrame(root, users.get_user_by_name("admin")).pack(fill="both", expand=True)
    root.mainloop()
