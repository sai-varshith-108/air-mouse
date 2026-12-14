# Air Mouse 🖱️

### Control your computer using hand gestures.

Air Mouse is a real-time, computer-vision-based virtual mouse that allows users to interact with their computer through hand gestures captured by a webcam.

Built using Python, OpenCV and MediaPipe, the application tracks hand movements, interprets specific gestures and translates them into mouse actions.

The project explores the practical application of computer vision, hand landmark detection and gesture recognition to create an alternative approach to human-computer interaction.

---

## ✨ Features

- **Real-Time Hand Tracking:** Detects and tracks hand landmarks using a webcam.
- **Gesture-Based Cursor Movement:** Controls mouse movement through hand positioning.
- **Left Click:** Recognizes an index finger and thumb pinch.
- **Right Click:** Recognizes a middle finger and thumb pinch.
- **Scroll Up:** Recognizes the thumb and little finger gesture.
- **Scroll Down:** Recognizes the thumb-only gesture.
- **Gesture Recognition:** Uses hand landmark positions and distance-based thresholds to identify gestures.
- **Cursor Smoothing:** Applies smoothening to reduce unwanted cursor movement.
- **Interactive Dashboard:** Provides an interface to adjust application settings.
- **Reset to Defaults:** Allows configurable parameters to be restored to their default values.

## 🖐️ Gesture Controls

| Hand Gesture | Mouse Action |
|---|---|
| Index finger + thumb pinch | Left Click |
| Middle finger + thumb pinch | Right Click |
| Thumb + little finger raised | Scroll Up |
| Thumb only | Scroll Down |
| Open palm / relaxed hand | Rest Mode |

Cursor movement is controlled through hand positioning within the tracking area.

## ⚙️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| OpenCV | Webcam input and image processing |
| MediaPipe | Hand detection and landmark tracking |
| NumPy | Numerical operations |
| PyAutoGUI | Mouse movement and interaction |
| Tkinter | Dashboard interface |

## 🏗️ Project Structure

```text
AirMouse/
│
├── main.py
├── hand_tracking.py
├── dashboard.py
├── config.py
├── requirements.txt
├── hand_landmarker.task
│
└── README.md
```

### Code Organization

- **main.py:** Main application entry point. Coordinates the webcam feed, hand tracking, gesture processing and mouse interaction.
- **hand_tracking.py:** Handles hand detection and landmark tracking using MediaPipe and OpenCV.
- **dashboard.py:** Implements the dashboard interface for interacting with application settings.
- **config.py:** Stores configurable parameters used by the application.
- **requirements.txt:** Lists the external Python dependencies required to run the project.
- **hand_landmarker.task:** MediaPipe hand landmark model asset required for hand tracking.

## 🚀 Getting Started

### Prerequisites

- Python installed on your computer.
- A working webcam.
- A desktop environment.
- An internet connection for installing dependencies.

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/sai-varshith-108/air-mouse.git
```

**2. Navigate into the project directory**

```bash
cd air-mouse
```

**3. Install the required dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the application**

```bash
python main.py
```

Allow webcam access if prompted.

## 📦 Model File

Air Mouse requires the `hand_landmarker.task` model file to initialize MediaPipe hand landmark detection.

This file is an essential runtime dependency and must remain in the location expected by the application.

**Important:** Make sure the model file is included when downloading or cloning the repository. Without it, the hand-tracking component cannot initialize correctly.

## 🎛️ Configuration

The application includes adjustable parameters for controlling tracking and gesture behaviour.

These include:

- Pinch detection threshold.
- Gesture release threshold.
- Scroll interval.
- Scroll step.
- Cursor smoothening.
- Tracking area.

The dashboard provides access to relevant controls and includes an option to restore default settings.

## 🧠 Concepts Explored

This project provided practical exposure to:

- Computer Vision and real-time image processing.
- Hand landmark detection.
- Gesture recognition.
- Coordinate mapping.
- Distance-based gesture detection.
- Threshold-based classification.
- Cursor movement and smoothening.
- Event-driven mouse interaction.
- Modular Python programming.
- GUI development using Tkinter.

## 📌 Project Scope

Air Mouse is an experimental implementation of gesture-based computer interaction.

Its current functionality focuses on cursor movement, clicking and scrolling. It does not aim to replace every operation available through a conventional mouse.

Performance may vary depending on webcam quality, lighting conditions, hand visibility and tracking stability.

## 🔮 Future Possibilities

Potential directions for further exploration include:

- Additional gesture controls.
- Improved gesture recognition.
- More advanced tracking and calibration.
- Expanded accessibility-oriented interaction features.

These are possible extensions and are not part of the current implementation.

## 👨‍💻 Author

**Sai Varshith**

AI & Data Science Undergraduate

---

*Built through experimentation, problem-solving and an interest in making human-computer interaction more intuitive.*
