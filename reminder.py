from datetime import datetime
import time
from plyer import notification
from voice import speak

TASK_FILE = "tasks.txt"
used_today = set()

def load_tasks():
    tasks = []
    try:
        with open(TASK_FILE, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")

                if len(parts) == 4:
                    tasks.append(parts)

                elif len(parts) == 3:
                    parts.append("0")  
                    tasks.append(parts)

    except FileNotFoundError:
        open(TASK_FILE, "w", encoding="utf-8").close()

    return tasks

def save_tasks(tasks):
    with open(TASK_FILE, "w", encoding="utf-8") as file:
        for t in tasks:
            file.write("|".join(t) + "\n")

print("🔔 Reminder service started")

while True:
    now = datetime.now()
    current_date = now.strftime("%Y-%m-%d")
    current_time = now.strftime("%H:%M")

    tasks = load_tasks()

    for task in tasks[:]:
        task_type, task_time, task_text, speak_flag = task

        if task_type == "once":
            if task_time == f"{current_date} {current_time}":
                notification.notify(
                    title="🔔 Reminder",
                    message=task_text,
                    timeout=10
                )

                if speak_flag == "1":
                    speak(task_text)

                tasks.remove(task)
                save_tasks(tasks)

        elif task_type == "daily":
            if task_time == current_time and tuple(task) not in used_today:
                notification.notify(
                    title="🔁 Daily reminder",
                    message=task_text,
                    timeout=10
                )

                if speak_flag == "1":
                    speak(task_text)

                used_today.add(tuple(task))

    if current_time == "00:00":
        used_today.clear()

    time.sleep(20)