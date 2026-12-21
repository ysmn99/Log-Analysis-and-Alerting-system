"""Reports screen: two reports computed by the database (GROUP BY), not raw records."""
import tkinter as tk
from tkinter import ttk
from database.alerts import get_top_failed_ips, get_events_by_type


class ReportsFrame(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        ttk.Button(self, text="Refresh", command=self.refresh).pack(anchor="e", padx=8, pady=6)

        ttk.Label(self, text="Report 1: top source IPs by failed logins",
                  font=("Segoe UI", 11, "bold")).pack(anchor="w", padx=8)
        self.ip_table = self.make_table("Source IP", "Failed logins", 10)

        ttk.Label(self, text="Report 2: imported events by type",
                  font=("Segoe UI", 11, "bold")).pack(anchor="w", padx=8, pady=(12, 0))
        self.type_table = self.make_table("Event type", "Events", 5)

        self.refresh()

    def make_table(self, first_title, second_title, height):
        table = ttk.Treeview(self, columns=("label", "count", "bar"), show="headings", height=height)
        table.heading("label", text=first_title)
        table.heading("count", text=second_title)
        table.heading("bar", text="")
        table.column("label", width=200)
        table.column("count", width=110)
        table.column("bar", width=450)
        table.pack(fill="x", padx=8, pady=4)
        return table

    def fill(self, table, rows, label_column, count_column):
        for item in table.get_children():
            table.delete(item)
        biggest = max((r[count_column] for r in rows), default=1)
        for r in rows:
            # a simple text bar, scaled so the biggest value is 30 characters wide
            bar = "\u2588" * max(1, round(r[count_column] * 30 / biggest))
            table.insert("", "end", values=(r[label_column], r[count_column], bar))

    def refresh(self):
        self.fill(self.ip_table, get_top_failed_ips()[:10], "source_ip", "failures")
        self.fill(self.type_table, get_events_by_type(), "event_type", "total")


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Reports test")
    root.geometry("900x520")
    ReportsFrame(root).pack(fill="both", expand=True)
    root.mainloop()
