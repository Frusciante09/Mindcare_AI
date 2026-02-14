import customtkinter as ctk
import subprocess
import sys
import os

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("MindCare AI")
app.geometry("700x600")
app.resizable(False, False)

# ================================
# HEADER
# ================================

header = ctk.CTkFrame(app, height=120, corner_radius=0)
header.pack(fill="x")

title = ctk.CTkLabel(
    header,
    text="MindCare AI Assistant",
    font=("Arial", 32, "bold")
)
title.pack(pady=40)

# ================================
# MAIN CARD
# ================================

main_card = ctk.CTkFrame(app, corner_radius=20)
main_card.pack(pady=40, padx=60, fill="both", expand=True)

subtitle = ctk.CTkLabel(
    main_card,
    text="Choose an option",
    font=("Arial", 20)
)
subtitle.pack(pady=20)

# ================================
# BUTTON STYLE
# ================================

button_style = {
    "width": 300,
    "height": 60,
    "corner_radius": 15,
    "font": ("Arial", 18, "bold")
}

# ================================
# FUNCTIONS
# ================================

def start_recognition():
    subprocess.Popen([sys.executable, "recognition_runner.py"])

def open_add_person():
    subprocess.Popen([sys.executable, "add_person_gui.py"])

def open_reminders():
    subprocess.Popen([sys.executable, "reminder_gui.py"])

# ================================
# BUTTONS
# ================================

btn1 = ctk.CTkButton(
    main_card,
    text="👤 Add Person",
    fg_color="#1f6aa5",
    hover_color="#144870",
    command=open_add_person,
    **button_style
)
btn1.pack(pady=15)

btn2 = ctk.CTkButton(
    main_card,
    text="📷 Start Recognition",
    fg_color="#1a8f5c",
    hover_color="#11603e",
    command=start_recognition,
    **button_style
)
btn2.pack(pady=15)

btn3 = ctk.CTkButton(
    main_card,
    text="⏰ Manage Reminders",
    fg_color="#a86b00",
    hover_color="#7a4d00",
    command=open_reminders,
    **button_style
)
btn3.pack(pady=15)

exit_btn = ctk.CTkButton(
    main_card,
    text="Exit",
    fg_color="#b22222",
    hover_color="#7a1717",
    command=app.destroy,
    **button_style
)
exit_btn.pack(pady=30)

app.mainloop()