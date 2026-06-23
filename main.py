import tkinter as tk
import subprocess
import csv
from tkinter import ttk

def register_student():

    subprocess.run(
        ["py", "src/register.py"]
    )

def train_model():

    subprocess.run(
        ["py", "src/train.py"]
    )
def start_attendance():

    subprocess.run(
        ["py", "src/recognize.py"]
    )
def view_attendance():

    window = tk.Toplevel(root)

    window.title("Attendance Records")

    window.geometry("700x400")

    table = ttk.Treeview(
        window,
        columns=("Name", "Date", "Time"),
        show="headings"
    )

    table.heading("Name", text="Name")
    table.heading("Date", text="Date")
    table.heading("Time", text="Time")

    table.column("Name", width=200)
    table.column("Date", width=150)
    table.column("Time", width=150)

    table.pack(fill="both", expand=True)

    try:

        with open(
            "attendance/attendance.csv",
            "r"
        ) as file:

            reader = csv.reader(file)

            next(reader)

            for row in reader:

                table.insert(
                    "",
                    tk.END,
                    values=row
                )

    except FileNotFoundError:

        tk.Label(
            window,
            text="No attendance records found!"
        ).pack(pady=20)
root = tk.Tk()

root.title("Smart Attendance System")

root.geometry("500x400")

title = tk.Label(
    root,
    text="Smart Attendance System",
    font=("Arial", 18, "bold")
)

register_btn = tk.Button(
    root,
    text="Register Student",
    width=25,
    height=2,
    command=register_student
)
register_btn.pack(pady=10)

train_btn = tk.Button(
    root,
    text="Train Model",
    width=25,
    height=2,
    command=train_model
)

train_btn.pack(pady=10)

attendance_btn = tk.Button(
    root,
    text="Start Attendance",
    width=25,
    height=2,
    command=start_attendance
)

attendance_btn.pack(pady=10)



view_btn = tk.Button(
    root,
    text="View Attendance",
    width=25,
    height=2,
    command=view_attendance
)

view_btn.pack(pady=10)

exit_btn = tk.Button(
    root,
    text="Exit",
    width=25,
    height=2,
    command=root.destroy
)

exit_btn.pack(pady=10)

root.mainloop()