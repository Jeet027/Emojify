
import tkinter as tk

root = tk.Tk()
root.title("Emojify - Tkinter Test")
root.geometry("600x400")
root.configure(bg="lightblue")

heading = tk.Label(
    root,
    text="EMOJIFY",
    font=("Arial", 28, "bold"),
    bg="lightblue",
    fg="black"
)
heading.pack(pady=40)

message = tk.Label(
    root,
    text="Tkinter is working successfully!",
    font=("Arial", 18),
    bg="lightblue",
    fg="darkgreen"
)
message.pack(pady=20)

button = tk.Button(
    root,
    text="QUIT",
    font=("Arial", 14),
    command=root.destroy
)
button.pack(pady=30)

root.mainloop()
