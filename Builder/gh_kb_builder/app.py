import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from pathlib import Path
import threading

from .config import APP_NAME, APP_VERSION
from .portable import knowledge_base_root, builder_root
from .builder import create_everything, rebuild_master_index
from .link_checker import generate_link_report
from .utils import open_with_default, find_libreoffice

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(f"{APP_NAME} - {APP_VERSION}")
        self.geometry("980x680")
        self.base_path = tk.StringVar(value=str(knowledge_base_root()))
        self.overwrite = tk.BooleanVar(value=False)
        self.build_ui()
        self.log("V3 runnable starter loaded.")
        self.log(f"Builder folder: {builder_root()}")
        self.log(f"Knowledge Base folder: {self.base_path.get()}")
        self.log(f"LibreOffice: {find_libreoffice() or 'Not found'}")

    def build_ui(self):
        main = ttk.Frame(self, padding=10)
        main.pack(fill="both", expand=True)

        ttk.Label(main, text="GH Knowledge Base Builder V3", font=("TkDefaultFont", 18, "bold")).pack(anchor="w")
        ttk.Label(main, text="Runnable starter: portable folder structure, Master Index generation, and link checking.").pack(anchor="w")

        lf = ttk.LabelFrame(main, text="Knowledge Base Location", padding=10)
        lf.pack(fill="x", pady=10)

        row = ttk.Frame(lf)
        row.pack(fill="x")
        ttk.Entry(row, textvariable=self.base_path).pack(side="left", fill="x", expand=True)
        ttk.Button(row, text="Browse", command=self.browse).pack(side="left", padx=5)
        ttk.Button(row, text="Use Parent Folder", command=lambda: self.base_path.set(str(knowledge_base_root()))).pack(side="left")

        ttk.Checkbutton(lf, text="Overwrite README files", variable=self.overwrite).pack(anchor="w", pady=5)

        actions = ttk.LabelFrame(main, text="Actions", padding=10)
        actions.pack(fill="x")

        buttons = [
            ("Create / Rebuild Knowledge Base", self.create_kb),
            ("Rebuild Master Index Only", self.rebuild),
            ("Check Links", self.check_links),
            ("Open Knowledge Base", self.open_kb),
            ("Open Master Index ODT", self.open_odt),
            ("Open Master Index PDF", self.open_pdf),
            ("Open Reports", self.open_reports),
            ("Open Builder Folder", self.open_builder),
        ]

        grid = ttk.Frame(actions)
        grid.pack(fill="x")
        for i, (label, cmd) in enumerate(buttons):
            ttk.Button(grid, text=label, command=cmd).grid(row=i//4, column=i%4, sticky="ew", padx=4, pady=4)
        for i in range(4):
            grid.columnconfigure(i, weight=1)

        logframe = ttk.LabelFrame(main, text="Output", padding=8)
        logframe.pack(fill="both", expand=True, pady=10)
        self.text = tk.Text(logframe, wrap="word")
        self.text.pack(side="left", fill="both", expand=True)
        scroll = ttk.Scrollbar(logframe, command=self.text.yview)
        scroll.pack(side="right", fill="y")
        self.text.config(yscrollcommand=scroll.set)

    def base(self):
        return Path(self.base_path.get()).expanduser()

    def log(self, msg):
        self.text.insert("end", str(msg) + "\n")
        self.text.see("end")
        self.update_idletasks()

    def browse(self):
        d = filedialog.askdirectory(initialdir=str(Path.home()))
        if d:
            self.base_path.set(d)

    def bg(self, func):
        def runner():
            try:
                func()
            except Exception as e:
                self.log(f"ERROR: {e}")
                messagebox.showerror("Error", str(e))
        threading.Thread(target=runner, daemon=True).start()

    def create_kb(self):
        def task():
            r = create_everything(self.base(), self.overwrite.get())
            self.log(r["message"])
            self.log(f"ODT: {r.get('odt')}")
            self.log(f"PDF: {r.get('pdf')}")
            messagebox.showinfo("Done", "Knowledge Base rebuild complete.")
        self.bg(task)

    def rebuild(self):
        def task():
            r = rebuild_master_index(self.base())
            self.log(r["message"])
            self.log(f"ODT: {r.get('odt')}")
            self.log(f"PDF: {r.get('pdf')}")
            messagebox.showinfo("Done", "Master Index rebuild complete.")
        self.bg(task)

    def check_links(self):
        def task():
            r = generate_link_report(self.base())
            self.log(f"Links checked: {r['total']}")
            self.log(f"Missing links: {r['missing']}")
            self.log(f"Report: {r['report_path']}")
            messagebox.showinfo("Link Report", f"Checked: {r['total']}\\nMissing: {r['missing']}")
        self.bg(task)

    def open_kb(self):
        open_with_default(self.base())

    def open_odt(self):
        open_with_default(self.base() / "Index" / "Master Index.odt")

    def open_pdf(self):
        open_with_default(self.base() / "Index" / "Master Index.pdf")

    def open_reports(self):
        (self.base() / "Reports").mkdir(exist_ok=True)
        open_with_default(self.base() / "Reports")

    def open_builder(self):
        open_with_default(builder_root())

def main():
    App().mainloop()
