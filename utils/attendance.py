import csv
import os
from datetime import datetime

ATTENDANCE_FILE = "attendance.csv"

def mark_attendance(name):
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M:%S")

    # Create file with header if it doesn't exist
    if not os.path.exists(ATTENDANCE_FILE):
        with open(ATTENDANCE_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Name", "Date", "Time"])

    # Read existing entries
    with open(ATTENDANCE_FILE, "r", newline="") as f:
        reader = csv.reader(f)
        rows = list(reader)

    # Check if already marked today
    for row in rows[1:]:
        if len(row) >= 2 and row[0] == name and row[1] == date_str:
            return False  # already marked today

    # Append new attendance
    with open(ATTENDANCE_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([name, date_str, time_str])

    print(f"[ATTENDANCE] Marked for {name} at {time_str}")
    return True