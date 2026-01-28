import sys
import tkinter as tk
from tkinter import filedialog
from typing import List, Union, Optional
from ..cli.console import error, warning


def select_file_or_archive(multiple: bool = False) -> Union[List[str], str, None]:
    try:
        root = tk.Tk()
        root.withdraw()
        root.update()

        filetypes = [
            ("Supported files", "*.png *.jpg *.jpeg *.zip *.rar"),
            ("Images", "*.png *.jpg *.jpeg"),
            ("Archives", "*.zip *.rar"),
            ("All files", "*.*")
        ]

        if multiple:
            paths = filedialog.askopenfilenames(
                title="Select one or more images/archives",
                filetypes=filetypes
            )
            root.destroy()
            selected = list(paths) if paths else None
        else:
            path = filedialog.askopenfilename(
                title="Select image or archive",
                filetypes=filetypes
            )
            root.destroy()
            selected = path if path else None

        if selected is None or (isinstance(selected, list) and not selected):
            warning("No file(s) selected")
            return None

        return selected

    except Exception as e:
        error(f"File dialog failed: {e}")
        return None


def select_folder(initial_dir: str = None) -> str:
    try:
        root = tk.Tk()
        root.withdraw()
        root.update()

        path = filedialog.askdirectory(
            title="Select export folder",
            initialdir=initial_dir
        )
        root.destroy()
        return path
    except Exception as e:
        error(f"Folder dialog failed: {e}")
        return ""