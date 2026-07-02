import tkinter as tk
from tkinter import messagebox
import random

number = random.randint(1, 100)
attempts = 0

root = tk.Tk()
root.title("🎯 Number Guessing Game")
root.geometry("500x420")
root.configure(bg="#181A20")
root.resizable(False, False)

title = tk.Label(
    root,
    text="🎯 Number Guessing Game",
    font=("Segoe UI", 24, "bold"),
    bg="#181A20",
    fg="#00E5FF"
)
title.pack(pady=20)

subtitle = tk.Label(
    root,
    text="Guess a number between 1 and 100",
    font=("Segoe UI", 12),
    bg="#181A20",
    fg="white"
)
subtitle.pack()

entry = tk.Entry(
    root,
    font=("Segoe UI", 20),
    justify="center",
    width=10,
    relief="flat",
    bd=8
)
entry.pack(pady=20)

attempt_label = tk.Label(
    root,
    text="Attempts: 0",
    font=("Segoe UI", 12),
    bg="#181A20",
    fg="white"
)
attempt_label.pack()

result = tk.Label(
    root,
    text="",
    font=("Segoe UI", 15, "bold"),
    bg="#181A20",
    fg="#00FF88"
)
result.pack(pady=15)


def check():
    global attempts, number

    try:
        guess = int(entry.get())
        attempts += 1
        attempt_label.config(text=f"Attempts: {attempts}")

        if guess < number:
            result.config(text="⬆️ Too Low! Try Higher", fg="orange")

        elif guess > number:
            result.config(text="⬇️ Too High! Try Lower", fg="orange")

        else:
            messagebox.showinfo(
                "Winner!",
                f"🎉 Congratulations!\nYou guessed it in {attempts} attempts."
            )
            number = random.randint(1, 100)
            attempts = 0
            attempt_label.config(text="Attempts: 0")
            result.config(text="🎮 New Game Started!", fg="#00FF88")
            entry.delete(0, tk.END)

    except:
        messagebox.showerror("Error", "Enter a valid number!")


def new_game():
    global number, attempts
    number = random.randint(1, 100)
    attempts = 0
    attempt_label.config(text="Attempts: 0")
    result.config(text="New Game Started!", fg="#00FF88")
    entry.delete(0, tk.END)


check_btn = tk.Button(
    root,
    text="CHECK GUESS",
    font=("Segoe UI", 14, "bold"),
    bg="#00C853",
    fg="white",
    relief="raised",
    padx=20,
    pady=8,
    command=check
)
check_btn.pack(pady=10)

new_btn = tk.Button(
    root,
    text="NEW GAME",
    font=("Segoe UI", 14, "bold"),
    bg="#2979FF",
    fg="white",
    relief="raised",
    padx=20,
    pady=8,
    command=new_game
)
new_btn.pack()

footer = tk.Label(
    root,
    text="Made with Python & Tkinter",
    font=("Segoe UI", 10),
    bg="#181A20",
    fg="gray"
)
footer.pack(side="bottom", pady=15)

root.mainloop()