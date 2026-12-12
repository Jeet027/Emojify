# 😊 Emojify – Real-Time Facial Emotion Recognition

**Emojify** is a Python-based computer vision project that detects human facial expressions in real time and converts the recognized emotions into corresponding emojis.

The project uses **Deep Learning (CNN)** for facial emotion classification and **OpenCV** for face detection through a webcam. It provides a graphical user interface (GUI) that displays the live camera feed, detected facial emotion, and its corresponding emoji.

## 🚀 Project Overview

Emotions play an important role in human communication. This project aims to bridge the gap between human facial expressions and digital communication by recognizing emotions from facial images and representing them through emojis.

Using a Convolutional Neural Network (CNN), the system classifies facial expressions into seven different emotional categories and dynamically displays the corresponding emoji.

## ✨ Features

- **Real-Time Face Detection:** Detects human faces using OpenCV's Haar Cascade Classifier.
- **Emotion Recognition:** Uses a trained CNN model to recognize facial expressions.
- **Seven Emotion Categories:** Identifies the following emotions:
  - 😠 Angry
  - 🤢 Disgusted
  - 😨 Fearful
  - 😊 Happy
  - 😐 Neutral
  - 😢 Sad
  - 😲 Surprised
- **Emoji Generation:** Displays a corresponding emoji based on the detected facial expression.
- **Live Webcam Integration:** Processes real-time video captured through a webcam.
- **Graphical User Interface:** Built using Tkinter to display the webcam feed, detected emotion, and emoji.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| TensorFlow / Keras | Deep learning and CNN model |
| OpenCV | Face detection and image processing |
| NumPy | Numerical computations |
| Tkinter | Graphical User Interface |
| Pillow (PIL) | Image processing and display |

## 🧠 Model Architecture

The project uses a **Convolutional Neural Network (CNN)** to classify facial expressions.

The model is designed to process grayscale facial images of size 48 × 48 pixels.

### CNN Architecture

1. Input Layer – 48 × 48 grayscale image.
2. Convolutional Layer – 32 filters with ReLU activation.
3. Convolutional Layer – 64 filters with ReLU activation.
4. Max Pooling Layer.
5. Dropout Layer – 25%.
6. Convolutional Layer – 128 filters with ReLU activation.
7. Max Pooling Layer.
8. Convolutional Layer – 128 filters with ReLU activation.
9. Max Pooling Layer.
10. Dropout Layer – 25%.
11. Flatten Layer.
12. Fully Connected Layer – 1024 neurons with ReLU activation.
13. Dropout Layer – 50%.
14. Output Layer – 7 neurons with Softmax activation.

### Model Training

The CNN model is trained using:
- Optimizer: Adam
- Learning Rate: 0.0001
- Loss Function: Categorical Crossentropy
- Batch Size: 64
- Training Epochs: 50
- Image Size: 48 × 48
- Color Mode: Grayscale

The trained model weights are saved in `recognition_model.weights.h5` and loaded during real-time emotion recognition.

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Emojify.git
```

### 2. Navigate to the Project Directory

```bash
cd Emojify
```

### 3. Install Required Dependencies

```bash
pip install numpy opencv-python pillow tensorflow
```

### 4. Prepare Project Files

Ensure that the following files and directories are available:

```text
Emojify/
│
├── Emojify.py
├── train.py
├── recognition_model.weights.h5
│
├── emojis/
│   ├── angry.jpeg
│   ├── disgusted.jpeg
│   ├── fearful.jpeg
│   ├── happy.jpeg
│   ├── neutral.jpeg
│   ├── sad.jpeg
│   └── surprised.jpeg
│
└── data/
    ├── train/
    └── test/
```

**Note:** The dataset should be organized into seven emotion-named class folders under both `data/train` and `data/test`. The trained weights file must be generated before running the application.

### 5. Run the Application

```bash
python Emojify.py
```

Allow webcam access when prompted. The application will start detecting faces and displaying the predicted emotion along with its corresponding emoji.

## ▶️ Model Training

If you want to train the CNN model again using your dataset, execute:

```bash
python train.py
```

After successful training, the model weights will be saved as:

```text
recognition_model.weights.h5
```

## 🔄 How It Works

The project follows a simple real-time emotion recognition pipeline:

1. **Webcam Capture:** Captures live video using the system's webcam.
2. **Face Detection:** OpenCV's Haar Cascade Classifier identifies faces in the captured frames.
3. **Image Preprocessing:** Converts the detected face into grayscale and resizes it to 48 × 48 pixels.
4. **Emotion Classification:** The CNN model predicts the facial emotion across seven categories.
5. **Emoji Mapping:** Maps the predicted emotion to its corresponding emoji image.
6. **GUI Display:** Displays the live webcam feed, predicted emotion, and emoji through the Tkinter interface.

## 🎯 Applications

- Human-Computer Interaction (HCI).
- Emotion-aware user interfaces.
- Interactive entertainment applications.
- Facial expression analysis.
- Computer vision and deep learning research.
- Emotion-based digital communication.

## 🔮 Future Enhancements

- Improve emotion recognition accuracy through model optimization.
- Add support for multiple face detection and emotion tracking.
- Integrate additional facial expressions and emoji categories.
- Develop a web-based interface for easier accessibility.
- Explore integration with chatbot and emotion-aware applications.

## 👨‍💻 Author

**Jitendra Bhaskar**

B.Tech – Computer Science and Engineering

Interested in Artificial Intelligence, Machine Learning, Deep Learning, and Computer Vision.

---

⭐ If you find this project interesting, consider giving this repository a star!

**Contributions, suggestions, and feedback are always welcome.**
