
import tkinter as tk
import cv2
from PIL import Image, ImageTk

root = tk.Tk()
root.title("Emojify - Webcam Test")
root.geometry("800x600")

video_label = tk.Label(root)
video_label.pack(pady=20)

cap = cv2.VideoCapture(0)

def update_frame():
    ret, frame = cap.read()

    if ret:
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        image = Image.fromarray(frame)
        image = image.resize((640, 480))

        photo = ImageTk.PhotoImage(image=image)
        video_label.configure(image=photo)
        video_label.image = photo

    root.after(30, update_frame)

def close_app():
    cap.release()
    root.destroy()

root.protocol("WM_DELETE_WINDOW", close_app)

update_frame()
root.mainloop()
