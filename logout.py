import tkinter as tk
import sys
import winsound

# Get username passed from login.py
username = sys.argv[1] if len(sys.argv) > 1 else "User"

# Logout messages per user
logout_messages = {
    "admin": "Disconnected from GodServer.",
    "root": "Disconnected from TecServer.",
    "robor": "Disconnected from WorkIOServer.",
    "Yashowant": "Disconnected from MainCoreServer."
}

def logout():
    # Play disconnect sound
    winsound.PlaySound("disconnect.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)
    root.destroy()

def minimize():
    root.iconify()

# --- GUI Setup ---
root = tk.Tk()
root.title("Server Logout")
root.geometry("360x170")
root.configure(bg="#2b2b2b")

msg = logout_messages.get(username, "Logged out successfully.")
tk.Label(root, text=msg, fg="white", bg="#2b2b2b", font=("Arial", 12)).pack(pady=30)

btn_frame = tk.Frame(root, bg="#2b2b2b")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Logout", command=logout, bg="red", fg="white", width=10).pack(side="left", padx=10)
tk.Button(btn_frame, text="Later", command=minimize, bg="gray", fg="white", width=10).pack(side="left", padx=10)

root.mainloop()
