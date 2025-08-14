import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import time
import threading
import winsound  # for sound playback on Windows

# --- Hardcoded credentials ---
credentials = {
    "admin": "admi123",
    "root": "root987",
    "robor": "robz153",
    "Lurax": "Lurax0987"
}

# --- Server connection messages ---
server_messages = {
    "admin": "You will be connected to GodServer!",
    "root": "You will connect with the TecServer!",
    "robor": "You will be connected to WorkIOServer!",
    "Lurax": "You will connect with the MainCoreServer!"
}

# --- Show loading animation ---
def show_loading_and_connect(username):
    loading_label = tk.Label(root_win, text="Connecting to server...", fg="white", bg="#1e1e1e", font=("Arial", 10))
    loading_label.pack(pady=10)
    root_win.update()

    # Simulate loading delay
    time.sleep(2)

    # Play connection sound
    winsound.PlaySound("connect.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)

    messagebox.showinfo("Login Success", server_messages[username])

    # Launch logout window and close login
    subprocess.Popen([sys.executable, "logout.py", username])
    root_win.destroy()

# --- Login logic ---
def login():
    username = username_entry.get()
    password = password_entry.get()

    if username in credentials and credentials[username] == password:
        threading.Thread(target=show_loading_and_connect, args=(username,)).start()
    else:
        messagebox.showerror("Login Failed", "Invalid username or password.")

# --- GUI Setup ---
root_win = tk.Tk()
root_win.title("VPN Server Connector")
root_win.geometry("300x220")
root_win.configure(bg="#1e1e1e")

# --- UI Elements ---
tk.Label(root_win, text="Username:", fg="white", bg="#1e1e1e").pack(pady=(20, 5))
username_entry = tk.Entry(root_win)
username_entry.pack()

tk.Label(root_win, text="Password:", fg="white", bg="#1e1e1e").pack(pady=(10, 5))
password_entry = tk.Entry(root_win, show="*")
password_entry.pack()

tk.Button(root_win, text="Connect", command=login, bg="#007acc", fg="white").pack(pady=20)

# --- Start GUI Loop ---
root_win.mainloop()
