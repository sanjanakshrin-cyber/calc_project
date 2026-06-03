import tkinter as tk
from playsound import playsound
import threading

# 🎀 Window
root = tk.Tk()
root.title("✨ Cute Calculator ✨")
root.geometry("420x620")

# 🌙 Theme state
dark_mode = False

# 🎨 Theme colors
light_theme = {
    "bg": "#ffe6f0",
    "entry": "#fff0f5",
    "text": "#ff4d88",
    "button": "#ffffff"
}

dark_theme = {
    "bg": "#1e1e2f",
    "entry": "#2d2d44",
    "text": "#ff99cc",
    "button": "#3a3a5a"
}

current_theme = light_theme

# 💖 Title
title = tk.Label(root, text="Cute Calculator 💖",
                 font=("Comic Sans MS", 18, "bold"))
title.pack(pady=8)

# 💫 Top Frame (IMPORTANT: fill x)
top_frame = tk.Frame(root)
top_frame.pack(pady=10, fill="x")

# 🌙 Toggle Button (TOP RIGHT ICON)
toggle_btn = tk.Button(top_frame,
                       text="🌙",
                       font=("Comic Sans MS", 12),
                       width=2,
                       height=1,
                       borderwidth=0,
                       command=lambda: toggle_theme())

toggle_btn.pack(anchor="ne", padx=10)

# 💖 Entry
entry = tk.Entry(top_frame, width=18,
                 font=("Comic Sans MS", 24, "bold"),
                 borderwidth=0,
                 justify="right")
entry.pack(pady=5, ipady=8)

# 📜 History
history_box = tk.Text(top_frame, height=6, width=32,
                      font=("Comic Sans MS", 10),
                      borderwidth=0)
history_box.pack(pady=5)
history_box.insert(tk.END, "History:\n")
history_box.config(state="disabled")

# 💫 Buttons Frame
frame = tk.Frame(root)
frame.pack(pady=15)

# 🎵 Sound
def play_click():
    try:
        playsound(r"click.mp3")
    except:
        pass

def sound_async():
    threading.Thread(target=play_click, daemon=True).start()

# 🧠 Functions
def click(value):
    sound_async()
    entry.insert(tk.END, value)

def clear():
    sound_async()
    entry.delete(0, tk.END)

def calculate():
    sound_async()
    expression = entry.get()
    try:
        allowed = "0123456789+-*/.()"
        for char in expression:
            if char not in allowed:
                raise ValueError

        result = eval(expression, {"__builtins__": None}, {})

        history_box.config(state="normal")
        history_box.insert(tk.END, f"{expression} = {result}\n")
        history_box.config(state="disabled")
        history_box.see(tk.END)

        entry.delete(0, tk.END)
        entry.insert(0, result)

    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Oops!")

# ✨ Animation
def press_effect(btn, original_color):
    btn.config(bg="#888888")
    root.after(100, lambda: btn.config(bg=original_color))

# 💫 Hover
def on_enter(e):
    e.widget['bg'] = "#555577"

def on_leave(e, color):
    e.widget['bg'] = color

# 🌙 THEME TOGGLE
def toggle_theme():
    global dark_mode, current_theme
    dark_mode = not dark_mode
    current_theme = dark_theme if dark_mode else light_theme
    apply_theme()

def apply_theme():
    root.configure(bg=current_theme["bg"])
    title.config(bg=current_theme["bg"], fg=current_theme["text"])
    top_frame.config(bg=current_theme["bg"])
    frame.config(bg=current_theme["bg"])

    entry.config(bg=current_theme["entry"],
                 fg=current_theme["text"],
                 insertbackground=current_theme["text"])

    history_box.config(bg=current_theme["entry"],
                       fg=current_theme["text"])

    toggle_btn.config(bg=current_theme["button"],
                      fg=current_theme["text"],
                      activebackground=current_theme["entry"])

    for btn in button_refs.values():
        btn.config(bg=current_theme["button"],
                   fg=current_theme["text"])

# 🔢 Buttons
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', 'C', '=', '+'
]

button_refs = {}

row = 0
col = 0

for btn_text in buttons:

    if btn_text == "C":
        action = clear
    elif btn_text == "=":
        action = calculate
    else:
        action = lambda b=btn_text: click(b)

    btn = tk.Button(frame,
                    text=btn_text,
                    width=5,
                    height=2,
                    font=("Comic Sans MS", 14, "bold"),
                    borderwidth=0,
                    command=lambda b=btn_text, a=action: [a(), press_effect(button_refs[b], current_theme["button"])])

    btn.grid(row=row, column=col, padx=8, pady=8)

    button_refs[btn_text] = btn

    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", lambda e, c=current_theme["button"]: on_leave(e, c))

    col += 1
    if col > 3:
        col = 0
        row += 1

# 🌸 Apply initial theme
apply_theme()

root.mainloop()
