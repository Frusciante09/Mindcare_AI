import customtkinter as ctk
import os

TASK_FILE = "tasks.txt"

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Reminder Manager")
app.geometry("450x500")

ctk.CTkLabel(app, text="Reminders", font=("Arial", 24, "bold")).pack(pady=20)

textbox = ctk.CTkTextbox(app, width=380, height=200)
textbox.pack(pady=10)


def load_reminders():
    textbox.delete("1.0", "end")
    if not os.path.exists(TASK_FILE):
        return

    with open(TASK_FILE, "r", encoding="utf-8") as f:
        for i, line in enumerate(f):
            parts = line.strip().split("|")
            if len(parts) >= 3:
                textbox.insert("end", f"{i}. {parts[1]} - {parts[2]}\n")


entry_text = ctk.CTkEntry(app, placeholder_text="Reminder text")
entry_text.pack(pady=5)

entry_time = ctk.CTkEntry(app, placeholder_text="HH:MM")
entry_time.pack(pady=5)


def add_reminder():
    text = entry_text.get()
    time_value = entry_time.get()

    if not text or not time_value:
        return

    with open(TASK_FILE, "a", encoding="utf-8") as f:
        f.write(f"DAILY|{time_value}|{text}|1\n")

    entry_text.delete(0, "end")
    entry_time.delete(0, "end")
    load_reminders()


ctk.CTkButton(app,
              text="Add Reminder",
              command=add_reminder,
              width=200,
              height=40).pack(pady=10)

entry_delete = ctk.CTkEntry(app, placeholder_text="Index to delete")
entry_delete.pack(pady=5)


def delete_reminder():
    index = entry_delete.get()

    if not index.isdigit():
        return

    index = int(index)

    with open(TASK_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()

    if 0 <= index < len(lines):
        lines.pop(index)

    with open(TASK_FILE, "w", encoding="utf-8") as f:
        f.writelines(lines)

    entry_delete.delete(0, "end")
    load_reminders()


ctk.CTkButton(app,
              text="Delete Reminder",
              fg_color="red",
              command=delete_reminder,
              width=200,
              height=40).pack(pady=10)

load_reminders()

app.mainloop()