import sys
from gui.camera_view import CameraView

from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QPushButton, QLabel, QMessageBox
)
from PyQt6.QtCore import Qt, QThread, pyqtSignal

# imports from your project
from ai.recognize_face import run_recognition_loop
from gui.register_dialog import RegisterDialog
from gui.attendance_view import AttendanceView


# Worker thread for camera (prevents GUI freeze)
class RecognitionWorker(QThread):
    error = pyqtSignal(str)

    def run(self):
        try:
            run_recognition_loop()
        except Exception as e:
            self.error.emit(str(e))


class Dashboard(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Face Attendance System")
        self.setGeometry(200, 100, 500, 400)

        # Background color
        self.setStyleSheet("background-color: #f5f5f5;")

        # Main layout
        main_layout = QVBoxLayout()
        main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.setSpacing(20)

        # Title
        title = QLabel("Face Attendance System")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
            font-size: 22px;
            font-weight: bold;
            color: #333;
        """)
        main_layout.addWidget(title)

        # Buttons
        self.btn_register = QPushButton("Register Employee")
        self.btn_start = QPushButton("Start Attendance")
        self.btn_view = QPushButton("View Attendance")

        # Style buttons
        for btn in [self.btn_register, self.btn_start, self.btn_view]:
            btn.setFixedHeight(50)
            btn.setFixedWidth(250)
            btn.setStyleSheet("""
                QPushButton {
                    font-size: 14px;
                    background-color: #4CAF50;
                    color: white;
                    border-radius: 10px;
                }
                QPushButton:hover {
                    background-color: #45a049;
                }
            """)
            main_layout.addWidget(btn, alignment=Qt.AlignmentFlag.AlignCenter)

        # Container
        container = QWidget()
        container.setLayout(main_layout)
        self.setCentralWidget(container)

        # Button actions
        self.btn_register.clicked.connect(self.open_register)
        self.btn_start.clicked.connect(self.start_attendance)
        self.btn_view.clicked.connect(self.open_attendance)

        self.worker = None

    # Open registration dialog
    def open_register(self):
        dialog = RegisterDialog(self)
        dialog.exec()

    # Start camera + recognition
    def start_attendance(self):
         self.camera_window = CameraView()
         self.camera_window.show()
         if self.worker and self.worker.isRunning():
            QMessageBox.information(self, "Info", "Attendance already running.")
            return

         self.worker = RecognitionWorker()
         self.worker.error.connect(self.show_error)
         self.worker.start()

    # Open attendance table
    def open_attendance(self):
        self.view = AttendanceView()
        self.view.show()

    # Error handler
    def show_error(self, message):
        QMessageBox.critical(self, "Error", message)


# Run app
def run_app():
    app = QApplication(sys.argv)
    window = Dashboard()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    run_app()