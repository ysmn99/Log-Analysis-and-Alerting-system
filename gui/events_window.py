import tkinter as tk
from tkinter import ttk
from database.events import search_events


class EventsFrame(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

    
        top = ttk.Frame(self)
        top.pack(fill="x", padx=8, pady=6)

        self.search_text = tk.StringVar()
        ttk.Entry(top, textvariable=self.search_text).pack(side="left")

        self.type_choice = tk.StringVar(value="All")
        ttk.Combobox(top, textvariable=self.type_choice, state="readonly",
                     values=["All", "failed_login", "invalid_user", "successful_login"]).pack(side="left", padx=6)

        ttk.Button(top, text="Search", command=self.refresh).pack(side="left")

        columns = ("time", "type", "user", "ip")
        self.table = ttk.Treeview(self, columns=columns, show="headings")
        self.table.heading("time", text="Time")
        self.table.heading("type", text="Type")
        self.table.heading("user", text="Username")
        self.table.heading("ip", text="Source IP")
        self.table.pack(fill="both", expand=True)

        self.refresh()

        self.search_text.trace_add("write", lambda *args: self.refresh())
        self.type_choice.trace_add("write", lambda *args: self.refresh())

    def refresh(self):
        for item in self.table.get_children():
            self.table.delete(item)

        rows = search_events(self.search_text.get(), self.type_choice.get())
        for r in rows:
            self.table.insert("", "end", values=(r["event_time"], r["event_type"], r["username"], r["source_ip"]))


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Events")
    root.geometry("900x500")
    EventsFrame(root).pack(fill="both", expand=True)
    root.mainloop()