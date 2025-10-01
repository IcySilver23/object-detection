# NEXA Vision - Object Detection System

NEXA Vision is an AI-powered object detection system that uses YOLOv8 to detect objects in real-time through your computer's camera. The application features a modern graphical interface and voice feedback capabilities.

## Features

- Real-time object detection using YOLOv8
- Modern GUI interface built with tkinter
- Voice feedback system that announces detected objects
- Toggle-able voice notifications
- Clean, dark-themed interface

## Requirements

- Python 3.x
- OpenCV (cv2)
- tkinter
- PIL (Python Imaging Library)
- ultralytics
- pyttsx3

## Project Structure

- `main.py` - The main application file containing the GUI and detection logic
- `yolov8n.pt` - The YOLOv8 model weights file

## Setup

1. Make sure you have Python installed on your system
2. Install the required packages:
   ```
   pip install opencv-python
   pip install ultralytics
   pip install pillow
   pip install pyttsx3
   ```
3. Run the application:
   ```
   python main.py
   ```

## Usage

1. Launch the application
2. The camera feed will automatically start and begin detecting objects
3. Use the voice toggle button to enable/disable voice announcements of detected objects
4. Objects will be highlighted with bounding boxes and labeled in real-time

## Model Information

The project uses YOLOv8n (nano version), which offers a good balance between speed and accuracy for real-time object detection. The model can detect a wide variety of objects from the COCO dataset classes.

## Credits

- Object detection powered by [YOLOv8](https://github.com/ultralytics/ultralytics)
- GUI built using Python's tkinter library
- Text-to-speech functionality provided by pyttsx3