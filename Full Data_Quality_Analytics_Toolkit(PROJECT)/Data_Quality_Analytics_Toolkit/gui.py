import os
import shutil
import tkinter as tk

from tkinter import filedialog
from tkinter import messagebox

from modules.data_loader import load_file
from modules.full_analysis import run_full_analysis
from modules.website_import import scrape_table
from modules.project_setup import create_project_structure
from modules.file_manager import organize_outputs


class DataToolkitGUI:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Data Quality & Analytics Toolkit"
        )

        self.root.geometry(
            "900x700"
        )

        self.selected_file = ""

        self.create_widgets()

    def create_widgets(self):

        title = tk.Label(
            self.root,
            text="Data Quality & Analytics Automation Toolkit",
            font=("Arial", 20, "bold")
        )

        title.pack(pady=20)

        tk.Label(
            self.root,
            text="Dataset File"
        ).pack()

        self.file_label = tk.Label(
            self.root,
            text="No Dataset Selected",
            fg="blue"
        )

        self.file_label.pack(pady=5)

        tk.Button(
            self.root,
            text="Browse Dataset",
            command=self.select_file,
            width=40
        ).pack(pady=10)

        tk.Label(
            self.root,
            text="Website URL (Optional)"
        ).pack()

        self.url_entry = tk.Entry(
            self.root,
            width=80
        )

        self.url_entry.pack(pady=10)

        tk.Label(
            self.root,
            text="Project Name"
        ).pack()

        self.project_name = tk.Entry(
            self.root,
            width=50
        )

        self.project_name.pack(pady=10)

        self.status_label = tk.Label(
            self.root,
            text="Ready",
            fg="green",
            font=("Arial", 11, "bold")
        )

        self.status_label.pack(pady=20)

        tk.Button(
            self.root,
            text="Run Analysis",
            command=self.run_analysis,
            bg="green",
            fg="white",
            width=40
        ).pack(pady=10)

        tk.Button(
            self.root,
            text="Exit",
            command=self.root.destroy,
            bg="red",
            fg="white",
            width=40
        ).pack(pady=10)

    def select_file(self):

        file_path = filedialog.askopenfilename(

            filetypes=[

                (
                    "Supported Files",
                    "*.csv *.xlsx *.xls *.json"
                ),

                (
                    "All Files",
                    "*.*"
                )

            ]

        )

        if file_path:

            self.selected_file = file_path

            self.file_label.config(
                text=file_path
            )

    def run_analysis(self):

        try:

            project_name = (
                self.project_name.get().strip()
            )

            if not project_name:

                messagebox.showerror(
                    "Error",
                    "Please enter a project name."
                )

                return

            self.status_label.config(
                text="Creating Project Folder..."
            )

            self.root.update()

            project_path = (
                create_project_structure(
                    project_name
                )
            )

            url = (
                self.url_entry.get().strip()
            )

            if url:

                self.status_label.config(
                    text="Importing Website Data..."
                )

                self.root.update()

                df = scrape_table(url)

                if df is None:

                    raise Exception(
                        "Website import failed."
                    )

            else:

                if not self.selected_file:

                    messagebox.showerror(
                        "Error",
                        "Select a dataset or enter a URL."
                    )

                    return

                raw_data_folder = os.path.join(
                    project_path,
                    "raw_data"
                )

                shutil.copy2(
                    self.selected_file,
                    raw_data_folder
                )

                self.status_label.config(
                    text="Loading Dataset..."
                )

                self.root.update()

                df = load_file(
                    self.selected_file
                )

            self.status_label.config(
                text="Running Analysis..."
            )

            self.root.update()

            run_full_analysis(df)

            self.status_label.config(
                text="Organizing Outputs..."
            )

            self.root.update()

            organize_outputs(
                project_path
            )

            self.status_label.config(
                text="Analysis Complete",
                fg="green"
            )

            self.root.update()

            try:
                os.startfile(project_path)
            except Exception:
                pass

            messagebox.showinfo(
                "Success",
                (
                    "Analysis Complete!\n\n"
                    f"Project Folder:\n{project_path}"
                )
            )

        except Exception as error:

            self.status_label.config(
                text="Failed",
                fg="red"
            )

            messagebox.showerror(
                "Application Error",
                str(error)
            )


if __name__ == "__main__":

    root = tk.Tk()

    app = DataToolkitGUI(root)

    root.mainloop()