# style.py
import tkinter as tk
from tkinter import ttk

def apply_styles(root):
    """
    Apply consistent styles to all Tkinter widgets using ttk.
    This includes button font, label font, entry padding, and background color.
    """
    style = ttk.Style()

    try:
        style.theme_use('clam')  # Safe, clean-looking theme
    except Exception as e:
        print(f"Theme error: {e}")
        # fallback to default
        style.theme_use('default')

    # Configure common widgets
    style.configure('TButton', font='Arial 10 bold', padding=5)
    style.configure('TLabel', font='Arial 10')
    style.configure('TEntry', padding=5)

    # Set default font for other Tk widgets (like tk.Label, tk.Entry)
    root.option_add('*Font', 'Arial 10')

    # Set the main window background color
    root.configure(bg="#f0f0f0")
