import tkinter as tk
from tkinter import messagebox, simpledialog, filedialog
import subprocess
import sys
import os
import shutil

# ------------------ START ATTENDANCE ------------------
def start_attendance():
    start_btn.config(state="disabled")

    status_label.config(text="📷 Camera running...", fg="blue")
    root.update()

    try:
        process = subprocess.Popen([sys.executable, "main.py"])

        def check_process():
            if process.poll() is None:
                root.after(500, check_process)
            else:
                status_label.config(text="✅ Attendance session ended", fg="green")
                start_btn.config(state="normal")

        check_process()

    except Exception as e:
        messagebox.showerror("Error", str(e))
        start_btn.config(state="normal")


# ------------------ VIEW ATTENDANCE ------------------
def view_attendance():
    if not os.path.exists("attendance.csv"):
        messagebox.showinfo("Info", "No attendance file found.")
        return

    try:
        os.startfile("attendance.csv")
    except Exception:
        messagebox.showerror("Error", "Unable to open file.")


# ------------------ CLEAR ATTENDANCE ------------------
def clear_attendance():
    if os.path.exists("attendance.csv"):
        os.remove("attendance.csv")
        messagebox.showinfo("Success", "Attendance cleared.")
    else:
        messagebox.showinfo("Info", "No file to delete.")


# ------------------ ADD STUDENT ------------------
def add_student():
    name = simpledialog.askstring("Input", "Enter student name:")

    if not name:
        return

    file_path = filedialog.askopenfilename(
        title="Select student image",
        filetypes=[("Image Files", "*.jpg *.jpeg *.png")]
    )

    if not file_path:
        return

    if not os.path.exists("dataset"):
        os.makedirs("dataset")

    new_path = f"dataset/{name}.jpg"

    # Prevent overwrite
    if os.path.exists(new_path):
        messagebox.showwarning("Warning", "Student already exists!")
        return

    try:
        shutil.copy(file_path, new_path)
        messagebox.showinfo("Success", f"{name} added.\nRestart app to apply changes.")
    except Exception as e:
        messagebox.showerror("Error", str(e))


# ------------------ GUI ------------------
root = tk.Tk()
root.title("AI Face Recognition Attendance System")
root.geometry("500x450")
root.configure(bg="#1e1e1e")

# Title
title = tk.Label(
    root,
    text="Face Recognition Attendance",
    font=("Arial", 18, "bold"),
    fg="white",
    bg="#1e1e1e"
)
title.pack(pady=15)

# Buttons
start_btn = tk.Button(
    root,
    text="Start Attendance",
    command=start_attendance,
    width=25,
    height=2,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 11)
)
start_btn.pack(pady=8)

view_btn = tk.Button(
    root,
    text="View Attendance",
    command=view_attendance,
    width=25,
    height=2,
    bg="#2196F3",
    fg="white",
    font=("Arial", 11)
)
view_btn.pack(pady=8)

add_btn = tk.Button(
    root,
    text="Add Student",
    command=add_student,
    width=25,
    height=2,
    bg="#9C27B0",
    fg="white",
    font=("Arial", 11)
)
add_btn.pack(pady=8)

clear_btn = tk.Button(
    root,
    text="Clear Attendance",
    command=clear_attendance,
    width=25,
    height=2,
    bg="#FF9800",
    fg="white",
    font=("Arial", 11)
)
clear_btn.pack(pady=8)

exit_btn = tk.Button(
    root,
    text="Exit",
    command=root.quit,
    width=25,
    height=2,
    bg="#f44336",
    fg="white",
    font=("Arial", 11)
)
exit_btn.pack(pady=10)

# Status Label
status_label = tk.Label(
    root,
    text="Ready",
    font=("Arial", 12),
    fg="yellow",
    bg="#1e1e1e"
)
status_label.pack(pady=10)

root.mainloop()