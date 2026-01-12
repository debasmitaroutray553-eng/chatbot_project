import tkinter as tk
from tkinter import scrolledtext
import datetime
from PIL import Image, ImageTk
import sys, os

# ---------------- BOT RESPONSES ---------------- #
responses = {
    "hi": "Hello 😊",
    "hello": "Hi there!",
    "hey": "Hey! How can I help you?",
    "how are you": "I'm doing well. Thanks for asking!",
    "your name": "I'm your desktop chatbot 🤖",
    "who created you": "You created me with Python 💻",
    "bye": "Bye! Take care ❤️",
    "good night": "Good night 🌙 Sweet dreams!",
    "good morning": "Good morning ☀️ Have a great day!",
    "thank you": "You're welcome 😊",
    "thanks": "Happy to help!",
    "help": "You can greet me, ask date/time, or chat casually.",
    "sad": "I'm here for you. Want to talk?",
    "happy": "That's great to hear 😄",
    "love": "Love is a beautiful thing ❤️",
    "study": "Focus for 25 minutes. You’ve got this 💪",
    "motivate me": "Discipline beats motivation. Start now.",
    "joke": "Why do programmers hate nature? Too many bugs 😄"
}

# ---------------- BOT LOGIC ---------------- #
def get_bot_reply(user_input):
    user_input = user_input.lower().strip()
    if "time" in user_input:
        return datetime.datetime.now().strftime("Current time: %I:%M %p")
    if "date" in user_input:
        return datetime.datetime.now().strftime("Today's date: %d-%m-%Y")
    for key in responses:
        if key in user_input:
            return responses[key]
    return "Hmm… I don’t understand yet 🤔"

# ---------------- GUI ---------------- #
def start_gui():
    root = tk.Tk()
    root.title("Desktop Chatbot")
    root.geometry("420x550")
    root.resizable(False, False)

    # ---- Load Robot Image ----
    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.abspath(".")
    robot_img_path = os.path.join(base_path, "robot.png")

    if os.path.exists(robot_img_path):
        img = Image.open(robot_img_path)
        img = img.resize((80, 80))
        photo = ImageTk.PhotoImage(img)
        img_label = tk.Label(root, image=photo)
        img_label.image = photo
        img_label.pack(pady=5)
    else:
        print(f"robot.png not found at {robot_img_path}")

    # ---- Chat Area ----
    chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, state="disabled", font=("Arial", 10))
    chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

    # ---- Entry Box ----
    entry = tk.Entry(root, font=("Arial", 11))
    entry.pack(padx=10, pady=5, fill=tk.X)
    entry.focus()

    # ---- Send Function ----
    def send_message(event=None):
        user_text = entry.get().strip()
        if not user_text:
            return
        chat_area.config(state="normal")
        chat_area.insert(tk.END, f"You: {user_text}\n")
        reply = get_bot_reply(user_text)
        chat_area.insert(tk.END, f"Bot: {reply}\n\n")
        chat_area.config(state="disabled")
        chat_area.yview(tk.END)
        entry.delete(0, tk.END)

    # ---- Send Button ----
    send_btn = tk.Button(root, text="Send", command=send_message)
    send_btn.pack(pady=5)

    # ---- Bind Enter Key ----
    entry.bind("<Return>", send_message)

    root.mainloop()
