import json
import time
import os

FILE_NAME = "reminders.json"

def load_reminders():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []

def save_reminders(reminders):
    with open(FILE_NAME, "w") as f:
        json.dump(reminders, f)

def add_reminder(task, minutes):
    reminders = load_reminders()

    reminders.append({
        "task": task,
        "time": time.time() + minutes * 60
    })

    save_reminders(reminders)

def check_reminders():
    reminders = load_reminders()
    current = time.time()

    remaining = []

    for reminder in reminders:
        if current >= reminder["time"]:
            print(f"\n🔔 Reminder: {reminder['task']}")
        else:
            remaining.append(reminder)

    save_reminders(remaining)