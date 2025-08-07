import tkinter as tk
from tkinter import scrolledtext
import random

def get_bot_response(user_input):
    user_input = user_input.lower()

    if user_input == "hello":
        return random.choice(["Hi there!", "Hello!", "Hey!"])
    elif user_input == "how are you":
        return random.choice(["I'm fine, thanks!", "Doing great, how about you?", "Feeling chatty today! 😄"])
    elif user_input == "what's your name":
        return "I'm AlphaBot, your Python buddy!"
    elif user_input == "thanks":
        return "You're welcome!"
    elif user_input == "help":
        return "You can say: hello, how are you, what's your name, bye"
    elif user_input == "bye":
        return "Goodbye! See you next time."
    else:
        return "Sorry, I didn't understand that. Type 'help' for options."

def send_message():
    user_msg = user_input.get()
    if user_msg.strip() == "":
        return

    chat_area.config(state='normal')
    chat_area.insert(tk.END, f"You: {user_msg}\n")
    response = get_bot_response(user_msg)
    chat_area.insert(tk.END, f"Bot: {response}\n\n")
    chat_area.see(tk.END)
    chat_area.config(state='disabled')
    
    user_input.delete(0, tk.END)

    if user_msg.lower() == "bye":
        root.after(2000, root.destroy)

# GUI Setup
root = tk.Tk()
root.title("Basic Chatbot")
root.geometry("400x500")
root.resizable(False, False)

# Chat area
chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Arial", 12), state='disabled')
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Input field
user_input = tk.Entry(root, font=("Arial", 12))
user_input.pack(padx=10, pady=5, fill=tk.X)
user_input.focus()

# Bind Enter key to send message
user_input.bind("<Return>", lambda event: send_message())

# Send button
send_button = tk.Button(root, text="Send", font=("Arial", 12), command=send_message)
send_button.pack(padx=10, pady=5)

# Run the GUI
root.mainloop()
