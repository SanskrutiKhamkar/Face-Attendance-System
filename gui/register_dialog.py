from PyQt6.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from ai.register_face import register_employee  # your existing function
import subprocess
import sys
from ai.encode_face import encode_faces

class RegisterDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Register Employee")

        layout = QVBoxLayout()

        self.input_name = QLineEdit()
        self.input_name.setPlaceholderText("Enter employee name")

        self.btn_capture = QPushButton("Capture Faces")
        self.btn_encode = QPushButton("Generate Embeddings")

        layout.addWidget(QLabel("Employee Name"))
        layout.addWidget(self.input_name)
        layout.addWidget(self.btn_capture)
        layout.addWidget(self.btn_encode)

        self.setLayout(layout)

        self.btn_capture.clicked.connect(self.capture)
        self.btn_encode.clicked.connect(self.encode)

    def capture(self):
        name = self.input_name.text().strip()
        if not name:
            QMessageBox.warning(self, "Error", "Enter a name")
            return

        register_employee(name)
        QMessageBox.information(self, "Done", "Images captured.")

    def encode(self):
        try:
            encode_faces()
            QMessageBox.information(self, "Done", "Embeddings updated successfully.")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))