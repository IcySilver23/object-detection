import cv2
import tkinter as tk
from PIL import Image, ImageTk
from ultralytics import YOLO
import pyttsx3
import threading
import time

# Load YOLOv8 model
model = YOLO("yolov8n.pt")

# Text-to-speech setup
spoken_labels = set()
voice_enabled = False
last_reset = time.time()

# Speak in background
def speak_object(name):
    engine = pyttsx3.init()
    engine.say(f"I see a {name}")
    engine.runAndWait()

# Voice toggle function
def toggle_voice():
    global voice_enabled
    voice_enabled = not voice_enabled
    voice_button.config(
        text=f"Voice: {'ON' if voice_enabled else 'OFF'}",
        bg="#16a085" if voice_enabled else "#2c3e50"
    )

# --- Tkinter GUI Setup ---
window = tk.Tk()
window.title("NEXA Vision")  # Give it an AI name!
window.configure(bg="#1e1e1e")
window.geometry("900x700")

# Title label
title = tk.Label(window, text="🔍 NEXA Vision AI", font=("Helvetica", 20, "bold"),
                 fg="#00ffcc", bg="#1e1e1e")
title.pack(pady=10)

# Video display area
video_frame = tk.Frame(window, bg="#1e1e1e", bd=2, relief="ridge")
video_frame.pack(pady=10)
video_label = tk.Label(video_frame)
video_label.pack()

# Toggle button
voice_button = tk.Button(
    window, text="Voice: OFF", command=toggle_voice,
    font=("Helvetica", 14), bg="#2c3e50", fg="white",
    activebackground="#34495e", activeforeground="white",
    relief="flat", padx=20, pady=10, bd=0
)
voice_button.pack(pady=15)

# --- Webcam Setup ---
cap = cv2.VideoCapture(0)

def update_frame():
    global last_reset
    ret, frame = cap.read()
    if not ret:
        return

    results = model(frame, stream=True)
    for r in results:
        boxes = r.boxes
        for box in boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            conf = box.conf[0]
            cls = int(box.cls[0])
            label_text = model.names[cls]

            # Draw box and label
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 200), 2)
            cv2.putText(frame, f"{label_text} {conf:.2f}", (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 200), 2)

            # Speak object name in background
            if voice_enabled and label_text not in spoken_labels:
                threading.Thread(target=speak_object, args=(label_text,), daemon=True).start()
                spoken_labels.add(label_text)

    # Clear spoken labels every 5 seconds
    if time.time() - last_reset > 5:
        spoken_labels.clear()
        last_reset = time.time()

    # Convert and show frame
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    img = Image.fromarray(frame_rgb)
    imgtk = ImageTk.PhotoImage(image=img)

    video_label.imgtk = imgtk
    video_label.configure(image=imgtk)
    window.after(10, update_frame)

# Clean shutdown
def on_close():
    cap.release()
    window.destroy()

window.protocol("WM_DELETE_WINDOW", on_close)
update_frame()
window.mainloop()
