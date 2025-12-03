import tkinter as tk
from tkinter import messagebox

# --- Fake user database ---
USERNAME = "admin"
PASSWORD = "1234"

# --- Function to handle login ---
def login():
    user = username_entry.get()
    pwd = password_entry.get()

    if user == USERNAME and pwd == PASSWORD:
        messagebox.showinfo("Login Successful", "Welcome!")
    else:
        messagebox.showerror("Login Failed", "Incorrect username or password")

# --- Main window ---
root = tk.Tk()
root.title("Login Page")
root.geometry("600x200")
root.resizable(False, False)

# --- Username label + textbox ---
tk.Label(root, text="Username").pack(pady=5)
username_entry = tk.Entry(root)
username_entry.pack(pady=5)

# --- Password label + textbox ---
tk.Label(root, text="Password").pack(pady=5)
password_entry = tk.Entry(root, show="*")
password_entry.pack(pady=5)

# --- Login button ---
tk.Button(root, text="Login", command=login).pack(pady=10)

# --- Start app ---
root.mainloop()
