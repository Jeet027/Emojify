
import os
import tkinter as tk
import cv2
import numpy as np

from PIL import Image, ImageTk

from keras.models import Sequential
from keras.layers import (
    Input, Rescaling, Dense, Dropout,
    Flatten, Conv2D, MaxPooling2D
)

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR, "recognition_model.weights.h5"
)

# --------------------------------------------------
# 2. CNN MODEL
# --------------------------------------------------

face_model = Sequential([
    Input(shape=(48, 48, 1)),
    Rescaling(1.0 / 255),

    Conv2D(32, (3, 3), activation='relu'),
    Conv2D(64, (3, 3), activation='relu'),
    MaxPooling2D(pool_size=(2, 2)),
    Dropout(0.25),

    Conv2D(128, (3, 3), activation='relu'),
    MaxPooling2D(pool_size=(2, 2)),

    Conv2D(128, (3, 3), activation='relu'),
    MaxPooling2D(pool_size=(2, 2)),
    Dropout(0.25),

    Flatten(),
    Dense(1024, activation='relu'),
    Dropout(0.5),
    Dense(7, activation='softmax')
])

face_model.load_weights(MODEL_PATH)

# --------------------------------------------------
# 3. EMOTION DICTIONARIES
# --------------------------------------------------

facial_dict = {
    0: "Angry",
    1: "Disgusted",
    2: "Fearful",
    3: "Happy",
    4: "Neutral",
    5: "Sad",
    6: "Surprised"
}

emojis_dict = {
    0: "angry.jpeg",
    1: "disgusted.jpeg",
    2: "fearful.jpeg",
    3: "happy.jpeg",
    4: "neutral.jpeg",
    5: "sad.jpeg",
    6: "surprised.jpeg"
}

# --------------------------------------------------
# 4. GLOBAL VARIABLES
# --------------------------------------------------

cap1 = None
show_text = [4]
emoji_images = {}

# --------------------------------------------------
# 5. LOAD EMOJI IMAGES
# --------------------------------------------------

def load_emojis():

    for index, filename in emojis_dict.items():

        path = os.path.join(
            BASE_DIR, "emojis", filename
        )

        if not os.path.exists(path):
            raise FileNotFoundError(
                "Emoji image not found: " + path
            )

        image = Image.open(path).convert("RGB")
        image = image.resize((220, 220))

        emoji_images[index] = ImageTk.PhotoImage(image)


# --------------------------------------------------
# 6. CAPTURE WEBCAM AND RECOGNIZE EMOTION
# --------------------------------------------------


def Capture_Image():

    global cap1, show_text

    try:
        # 1. Capture webcam frame
        ret, frame1 = cap1.read()

        if not ret or frame1 is None:
            print("ERROR: Could not read webcam frame")
            return

        # 2. Resize webcam frame
        frame1 = cv2.resize(frame1, (600, 500))

        # 3. Convert frame to grayscale for face detection
        gray = cv2.cvtColor(
            frame1,
            cv2.COLOR_BGR2GRAY
        )

        # 4. Detect faces
        faces = bound_box.detectMultiScale(
            gray,
            scaleFactor=1.3,
            minNeighbors=5,
            minSize=(30, 30)
        )

        # 5. Process the largest detected face
        if len(faces) > 0:

            x, y, w, h = max(
                faces,
                key=lambda face: face[2] * face[3]
            )

            # Extract face from grayscale image
            face = gray[y:y+h, x:x+w]

            # Resize face to CNN input dimensions
            face = cv2.resize(face, (48, 48))

            # Prepare input for CNN
            face_input = np.expand_dims(
                face,
                axis=(0, -1)
            ).astype("float32")

            # 6. Predict emotion
            prediction = face_model.predict(
                face_input,
                verbose=0
            )

            emotion_index = int(
                np.argmax(prediction[0])
            )

            # Update global emotion variable
            show_text[0] = emotion_index

            emotion = facial_dict[emotion_index]

            # 7. Draw face rectangle
            cv2.rectangle(
                frame1,
                (x, y),
                (x+w, y+h),
                (0, 255, 0),
                2
            )

            # Display predicted emotion
            cv2.putText(
                frame1,
                emotion,
                (x, y-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (0, 255, 0),
                2
            )

        # 8. Convert frame for Tkinter display
        frame1 = cv2.cvtColor(
            frame1,
            cv2.COLOR_BGR2RGB
        )

        img = Image.fromarray(frame1)
        imgtk = ImageTk.PhotoImage(image=img)

        # 9. Update webcam label
        lmain.configure(image=imgtk)
        lmain.imgtk = imgtk

    except Exception as e:
        print("CAPTURE ERROR:", repr(e))

    finally:
        if root.winfo_exists():
            root.after(30, Capture_Image)



# --------------------------------------------------
# 7. DISPLAY EMOJI
# --------------------------------------------------

def Get_Emoji():

    try:

        emotion_index = show_text[0]

        lmain2.configure(
            image=emoji_images[emotion_index]
        )

        lmain2.imgtk = emoji_images[emotion_index]

        lmain3.configure(
            text=facial_dict[emotion_index]
        )

    except Exception as e:
        print("Emoji error:", e)

    finally:

        if root.winfo_exists():
            root.after(100, Get_Emoji)


# --------------------------------------------------
# 8. CLOSE APPLICATION
# --------------------------------------------------

def close_app():

    global cap1

    if cap1 is not None:
        cap1.release()
        cap1 = None

    root.destroy()


# --------------------------------------------------
# 9. MAIN GUI
# --------------------------------------------------

if __name__ == "__main__":

    root = tk.Tk()

    root.title("Emojify - Real Time Emotion Recognition")
    root.geometry("1100x720")
    root.configure(bg="black")
    root.resizable(True, True)

    # Face detector
    bound_box = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_frontalface_default.xml"
    )

    if bound_box.empty():
        raise RuntimeError("Haar Cascade could not load")

    # Heading
    heading = tk.Label(
        root,
        text="EMOJIFY",
        font=("Arial", 35, "bold"),
        bg="black",
        fg="white"
    )

    heading.pack(pady=20)

    # Main content
    content = tk.Frame(root, bg="black")
    content.pack(
        expand=True,
        fill="both",
        padx=30,
        pady=20
    )

    # Webcam
    lmain = tk.Label(
        content,
        bg="black"
    )

    lmain.pack(
        side="left",
        padx=20,
        expand=True
    )

    test_label = tk.Label(
    content,
    text="TKINTER DISPLAY TEST",
    font=("Arial", 25, "bold"),
    bg="black",
    fg="yellow"
    )

    test_label.pack()

    # Right frame
    right_frame = tk.Frame(
        content,
        bg="black"
    )

    right_frame.pack(
        side="right",
        padx=30
    )

    # Emotion text
    lmain3 = tk.Label(
        right_frame,
        text="Neutral",
        font=("Arial", 30, "bold"),
        bg="black",
        fg="white"
    )

    lmain3.pack(pady=20)

    # Emoji
    lmain2 = tk.Label(
        right_frame,
        bg="black"
    )

    lmain2.pack(pady=20)

    # Load emojis
    load_emojis()

    # Quit button
    exitbutton = tk.Button(
        root,
        text="QUIT",
        fg="red",
        font=("Arial", 18, "bold"),
        command=close_app
    )

    exitbutton.pack(
        side="bottom",
        pady=20
    )

    # Initialize webcam
    cap1 = cv2.VideoCapture(0)

    if not cap1.isOpened():
        cap1.release()
        root.destroy()
        raise RuntimeError("Cannot access webcam")

    print("Emojify started successfully!")

    # Start callbacks
    root.after(100, Capture_Image)
    root.after(100, Get_Emoji)

    root.mainloop()
