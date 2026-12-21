import tkinter as tk
from tkinter import ttk
from database.events import search_events

class EventsFrame(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        columns = ("time", "type", "user", "ip")
        self.table = ttk.Treeview(self, columns=columns, show="headings")
        self.table.heading("time", text="Time")
        self.table.heading("type", text="Type")
        self.table.heading("user", text="Username")
        self.table.heading("ip", text="Source IP")
        self.table.pack(fill="both", expand=True)
        self.refresh()
    def refresh(self):
        for item in self.table.get_children():
            self.table.delete(item)

        rows = search_events("", "All")
        for r in rows:
            self.table.insert("", "end", values=(r["event_time"], r["event_type"], r["username"], r["source_ip"]))
        


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Events")
    root.geometry("900x500")
    EventsFrame(root).pack(fill="both", expand=True)
    root.mainloop()

