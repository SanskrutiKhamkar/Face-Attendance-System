import cv2
import pickle
import face_recognition
import time

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt6.QtGui import QImage, QPixmap
from PyQt6.QtCore import QTimer

from utils.attendance import mark_attendance


class CameraView(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Attendance Camera")
        self.setGeometry(300, 200, 700, 500)

        layout = QVBoxLayout()

        self.label = QLabel("Starting camera...")
        self.label.setStyleSheet("background-color: black;")
        layout.addWidget(self.label)

        self.setLayout(layout)

        # Load embeddings
        with open("embeddings/faces.pkl", "rb") as f:
            self.data = pickle.load(f)

        self.cap = cv2.VideoCapture(0)

        self.marked = False
        self.mark_time = None
        self.marked_name = None

        # Timer (like loop)
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_frame)
        self.timer.start(30)

    def update_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            return

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        boxes = face_recognition.face_locations(rgb)
        encodings = face_recognition.face_encodings(rgb, boxes)

        for (top, right, bottom, left), encoding in zip(boxes, encodings):
            matches = face_recognition.compare_faces(self.data["encodings"], encoding)
            name = "Unknown"

            if True in matches:
                matchedIdxs = [i for i, b in enumerate(matches) if b]
                counts = {}
                for i in matchedIdxs:
                    n = self.data["names"][i]
                    counts[n] = counts.get(n, 0) + 1
                name = max(counts, key=counts.get)

            # Draw rectangle
            cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
            cv2.putText(frame, name, (left, top - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

            # Mark attendance once
            if name != "Unknown" and not self.marked:
                mark_attendance(name)
                self.marked = True
                self.mark_time = time.time()
                self.marked_name = name

        # Show success message
        if self.marked:
            cv2.putText(frame, f"✔ Marked: {self.marked_name}",
                        (20, 40), cv2.FONT_HERSHEY_SIMPLEX,
                        0.9, (0, 200, 0), 3)

            if time.time() - self.mark_time > 1.5:
                self.close_camera()
                return

        # Convert to Qt format
        h, w, ch = frame.shape
        bytes_per_line = ch * w
        qt_img = QImage(frame.data, w, h, bytes_per_line, QImage.Format.Format_BGR888)

        self.label.setPixmap(QPixmap.fromImage(qt_img))

    def close_camera(self):
        self.timer.stop()
        self.cap.release()
        self.close()