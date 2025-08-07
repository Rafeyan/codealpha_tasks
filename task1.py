import tkinter as tk
from tkinter import messagebox
import random

# ----- Game Setup -----
words = ["computer", "python", "codealpha", "linkedin", "apple", "microsoft", "internship"]
cpu_word = random.choice(words)
guessed = []
attempts = 6
show = ["_" for _ in cpu_word]

# ----- Functions -----
def guess_letter():
    global attempts

    letter = entry.get().lower()
    entry.delete(0, tk.END)

    # Input validation
    if not letter.isalpha() or len(letter) != 1:
        messagebox.showwarning("Invalid Input", "Please enter a single alphabetic letter!")
        return

    if letter in guessed:
        messagebox.showinfo("Already Guessed", f"You already guessed '{letter}'!")
        return

    guessed.append(letter)

    if letter in cpu_word:
        for i in range(len(cpu_word)):
            if cpu_word[i] == letter:
                show[i] = letter
        update_display()
        if "_" not in show:
            messagebox.showinfo("You Win!", f"🎉 Congrats! You guessed the word: {cpu_word}")
            root.quit()
    else:
        attempts_left.set(f"Attempts Left: {attempts - 1}")
        attempts -= 1
        update_display()
        if attempts == 0:
            messagebox.showerror("Game Over", f"No attempts left! The word was: {cpu_word}")
            root.quit()

def update_display():
    word_display.set(" ".join(show))
    guessed_display.set("Guessed Letters: " + " ".join(guessed))

# ----- GUI Setup -----
root = tk.Tk()
root.title("Hangman Game - By M. Rafyan")

word_display = tk.StringVar(value=" ".join(show))
guessed_display = tk.StringVar(value="Guessed Letters: ")
attempts_left = tk.StringVar(value=f"Attempts Left: {attempts}")

# Layout
tk.Label(root, text="TASK 1 Of CODE ALPHA!", font=("Arial", 14, "bold")).pack(pady=5)
tk.Label(root, text="Welcome to Hangman Game by M. Rafyan", font=("Arial", 12)).pack()

tk.Label(root, textvariable=word_display, font=("Courier", 24)).pack(pady=10)
tk.Label(root, textvariable=guessed_display, font=("Arial", 10)).pack()
tk.Label(root, textvariable=attempts_left, font=("Arial", 10, "bold")).pack(pady=5)

entry = tk.Entry(root, font=("Arial", 14), width=5, justify="center")
entry.pack()
tk.Button(root, text="Guess", command=guess_letter, font=("Arial", 12)).pack(pady=10)

# Run the app
root.mainloop()