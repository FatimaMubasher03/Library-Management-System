import ttkbootstrap as tb
from ttkbootstrap.constants import *
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from library import Library
from book import Book
from student import Student

# ----------------- INIT THEME -----------------
current_theme = "superhero"  # default dark mode
root = tb.Window(themename=current_theme)
root.title("Library Management System")
root.geometry("700x500")
root.withdraw()  # Hide until login

style = root.style
root.option_add('*Font', 'Arial 10')

# ----------------- BACKEND -----------------
library = Library()
current_student = None


# ----------------- THEME SWITCHER -----------------
def change_theme():
    new_theme = simpledialog.askstring("Theme", "Enter theme (e.g. flatly, superhero, darkly):")
    if new_theme:
        try:
            root.style.theme_use(new_theme)
        except:
            messagebox.showerror("Error", "Invalid theme name.")


# ----------------- LOGIN SCREEN -----------------
def login_screen():
    login_win = tk.Toplevel()
    login_win.title("Login")
    login_win.geometry("300x250")
    login_win.grab_set()

    ttk.Label(login_win, text="Student ID").pack(pady=5)
    login_id = ttk.Entry(login_win)
    login_id.pack()

    ttk.Label(login_win, text="Password").pack(pady=5)
    login_password = ttk.Entry(login_win, show='*')
    login_password.pack()

    def login():
        global current_student
        student = library.login_student(login_id.get(), login_password.get())
        if student:
            current_student = student
            messagebox.showinfo("Success", f"Welcome {student.name}!")
            login_win.destroy()
            root.deiconify()
        else:
            messagebox.showerror("Failed", "Invalid credentials")

    def register():
        name = simpledialog.askstring("Register", "Enter Name:")
        student_id = simpledialog.askstring("Register", "Choose Student ID:")
        password = simpledialog.askstring("Register", "Choose Password:")

        if not (name and student_id and password):
            messagebox.showwarning("Incomplete", "Please fill all fields.")
            return

        student = Student(name, student_id, password)
        if library.register_student(student):
            messagebox.showinfo("Registered", f"Account created!\nLogin ID: {student_id}\nPassword: {password}")
        else:
            messagebox.showwarning("Exists", "User already exists.")

    ttk.Button(login_win, text="Login", command=login).pack(pady=10)
    ttk.Button(login_win, text="Register", command=register).pack()


# ----------------- MENU BAR -----------------
menu_bar = tk.Menu(root)
root.config(menu=menu_bar)
theme_menu = tk.Menu(menu_bar, tearoff=0)
theme_menu.add_command(label="Switch Theme", command=change_theme)
menu_bar.add_cascade(label="Themes", menu=theme_menu)


# ----------------- GUI TABS -----------------
notebook = ttk.Notebook(root)
notebook.pack(fill='both', expand=True)

# ----- Tab: Add Book -----
add_tab = ttk.Frame(notebook)
notebook.add(add_tab, text='Add Book')

ttk.Label(add_tab, text="Book ID").grid(row=0, column=0)
ttk.Label(add_tab, text="Title").grid(row=1, column=0)
ttk.Label(add_tab, text="Author").grid(row=2, column=0)
ttk.Label(add_tab, text="Genre").grid(row=3, column=0)
ttk.Label(add_tab, text="Year").grid(row=4, column=0)

book_id = ttk.Entry(add_tab)
title = ttk.Entry(add_tab)
author = ttk.Entry(add_tab)
genre = ttk.Entry(add_tab)
year = ttk.Entry(add_tab)

book_id.grid(row=0, column=1)
title.grid(row=1, column=1)
author.grid(row=2, column=1)
genre.grid(row=3, column=1)
year.grid(row=4, column=1)

def add_book():
    b = Book(book_id.get(), title.get(), author.get(), genre.get(), year.get())
    if library.add_book(b):
        messagebox.showinfo("Success", "Book Added!")
    else:
        messagebox.showwarning("Error", "Book ID already exists.")

ttk.Button(add_tab, text="Add Book", command=add_book).grid(row=5, column=0, columnspan=2, pady=10)

# ----- Tab: Issue Book -----
issue_tab = ttk.Frame(notebook)
notebook.add(issue_tab, text='Issue Book')

ttk.Label(issue_tab, text="Book ID").pack(pady=10)
issue_entry = ttk.Entry(issue_tab)
issue_entry.pack()

def issue_book():
    if not current_student:
        messagebox.showerror("Error", "Please login first.")
        return
    success = library.issue_book(issue_entry.get(), current_student.student_id)
    if success:
        messagebox.showinfo("Issued", "Book issued successfully.")
    else:
        messagebox.showerror("Failed", "Book unavailable or already issued.")

ttk.Button(issue_tab, text="Issue", command=issue_book).pack(pady=10)

# ----- Tab: Return Book -----
return_tab = ttk.Frame(notebook)
notebook.add(return_tab, text='Return Book')

ttk.Label(return_tab, text="Book ID").pack(pady=10)
return_entry = ttk.Entry(return_tab)
return_entry.pack()

def return_book():
    if not current_student:
        messagebox.showerror("Error", "Please login first.")
        return
    success = library.return_book(return_entry.get(), current_student.student_id)
    if success:
        messagebox.showinfo("Returned", "Book returned successfully.")
    else:
        messagebox.showerror("Failed", "Return failed.")

ttk.Button(return_tab, text="Return", command=return_book).pack(pady=10)

# ----- Tab: View All -----
view_tab = ttk.Frame(notebook)
notebook.add(view_tab, text='All Books')

def show_all_books():
    text_box.delete(1.0, tk.END)
    for book in library.get_all_books():
        status = "Issued" if book.is_issued else "Available"
        text_box.insert(tk.END, f"{book.id} | {book.title} | {book.author} | {book.genre} | {book.year} | {status}\n")

ttk.Button(view_tab, text="Refresh Book List", command=show_all_books).pack(pady=5)
text_box = tk.Text(view_tab, height=20, width=80)
text_box.pack()

# Run app
login_screen()
root.mainloop()
