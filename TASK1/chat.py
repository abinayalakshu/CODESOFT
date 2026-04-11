import tkinter as tk

root = tk.Tk()
root.title("AI Chat ")
root.geometry("400x550")
root.config(bg="#0f172a")  
chat = tk.Text(
    root,
    wrap="word",
    bg="#020617",          
    fg="white",
    font=("Arial", 12)
)
chat.pack(padx=10, pady=10, fill="both", expand=True)

entry = tk.Entry(
    root,
    font=("Arial", 12),
    bg="#1e293b",
    fg="white",
    insertbackground="white"  
)
entry.pack(fill="x", padx=10, pady=5)

def reply(msg):
    msg = msg.lower()

    if "hi" in msg:
        return "Hey 👋 I'm your AI, ready to help you anytime!"
    elif "how are you" in msg:
        return "I'm doing great! Always learning and improving 😄"
    elif "name" in msg:
        return "I'm your AI assistant 🤖"
    elif "ai" in msg:
        return "AI helps machines think and respond intelligently 💡"
    elif "bye" in msg:
        return "Goodbye 👋 Come back anytime!"
    else:
        return "Interesting... tell me more 😊"

def send(e=None):
    text = entry.get().strip()
    if not text:
        return

    chat.insert("end", "You: " + text + "\n", "user")
    chat.insert("end", "AI: " + reply(text) + "\n\n", "ai")

    chat.see("end")
    entry.delete(0, "end")

entry.bind("<Return>", send)


chat.tag_config("user", foreground="#38bdf8")  
chat.tag_config("ai", foreground="#22c55e")    

chat.insert("end", "AI: Hello 👋 start typing...\n\n", "ai")

root.mainloop()