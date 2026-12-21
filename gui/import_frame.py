import tkinter as tk
from pathlib import Path
from tkinter import ttk, filedialog, messagebox
from core.importer import import_log


class ImportFrame(ttk.Frame):
    def __init__(self, parent, user_id, on_done):
        super().__init__(parent)
        self.user_id = user_id
        self.on_done = on_done
        self.file_path = ""

        ttk.Label(self, text="Host name:").pack(side="left", padx=(8, 4))
        self.host_name = tk.StringVar()
        ttk.Entry(self, textvariable=self.host_name, width=16).pack(side="left")

        ttk.Button(self, text="Choose file...", command=self.choose_file).pack(side="left", padx=8)
        self.file_label = ttk.Label(self, text="no file chosen")
        self.file_label.pack(side="left")

        ttk.Button(self, text="Import", command=self.run_import).pack(side="right", padx=8)

    def choose_file(self):
        path = filedialog.askopenfilename(
            title="Choose a log file",
            filetypes=[("Log files", "*.log *.txt"), ("All files", "*.*")])
        if path:  # empty if the user pressed Cancel
            self.file_path = path
            self.file_label.config(text=Path(path).name)

    def run_import(self):
        host = self.host_name.get().strip()
        if not host or not self.file_path:
            messagebox.showwarning("Missing info", "Type a host name and choose a log file first.")
            return
        try:
            import_id = import_log(self.file_path, host, self.user_id)
        except (ValueError, OSError) as error:
            messagebox.showerror("Import failed", str(error))
            return
        messagebox.showinfo("Import finished", f"Import #{import_id} saved.")
        self.on_done()


if __name__ == "__main__":
    from database import users
    from gui.events_window import EventsFrame

    root = tk.Tk()
    root.title("Import test")
    root.geometry("900x550")

    events = EventsFrame(root)
    admin = users.get_user_by_name("admin")
    ImportFrame(root, admin["user_id"], events.refresh).pack(fill="x", pady=6)
    events.pack(fill="both", expand=True)
    root.mainloop()