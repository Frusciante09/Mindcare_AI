import subprocess
import sys

task_type = input("Тип задачи (once / daily): ").strip().lower()
task_text = input("Что нужно сделать? ")

if task_type == "once":
    date = input("Введите дату (ГГГГ-ММ-ДД): ")
    time = input("Введите время (ЧЧ:ММ): ")
    line = f"once|{date} {time}|{task_text}\n"

elif task_type == "daily":
    time = input("Введите время (ЧЧ:ММ): ")
    line = f"daily|{time}|{task_text}\n"

else:
    print("❌ Неверный тип задачи")
    exit()

with open("tasks.txt", "a", encoding="utf-8") as file:
    file.write(line)

print("✅ Задача сохранена")
subprocess.run([sys.executable, "reminder.py"])