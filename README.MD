# Face Mesh Detection using MediaPipe and OpenCV

A real-time computer vision application that detects and visualizes 468+ facial landmarks using MediaPipe Face Landmarker and OpenCV. The application captures webcam input, processes facial features, and overlays a facial mesh on the detected face.

## Features

* Real-time facial landmark detection
* 468+ face mesh points visualization
* Webcam-based live tracking
* Mirror view for natural interaction
* Lightweight and efficient implementation

## Technologies Used

* Python
* OpenCV
* MediaPipe Face Landmarker

## Installation

1. Create and activate a virtual environment:

```bash
python -m venv venv
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Place the `face_landmarker.task` model file in the project directory.

4. Run the application:

```bash
python face.py
```

## Usage

* Launch the application.
* Allow webcam access.
* A facial mesh will be displayed on the detected face in real time.
* Press `Esc` to exit.

## Project Outcome

Successfully implemented real-time face landmark detection and visualization using computer vision techniques, demonstrating practical experience with OpenCV, MediaPipe, and webcam-based image processing.
