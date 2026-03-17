import csv
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem,
    QHeaderView, QPushButton, QHBoxLayout
)
from PyQt6.QtCore import Qt


class AttendanceView(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Attendance Log")
        self.setGeometry(300, 200, 600, 350)

        layout = QVBoxLayout()

        # Buttons
        btn_layout = QHBoxLayout()
        self.btn_refresh = QPushButton("Refresh")
        self.btn_close = QPushButton("Close")

        btn_layout.addWidget(self.btn_refresh)
        btn_layout.addWidget(self.btn_close)

        layout.addLayout(btn_layout)

        # Table
        self.table = QTableWidget()
        layout.addWidget(self.table)

        self.setLayout(layout)

        # Events
        self.btn_refresh.clicked.connect(self.load_data)
        self.btn_close.clicked.connect(self.close)

        self.load_data()

    def load_data(self):
        try:
            with open("attendance.csv", "r") as f:
                reader = list(csv.reader(f))
        except FileNotFoundError:
            reader = [["Name", "Date", "Time"]]

        self.table.clear()

        self.table.setRowCount(len(reader) - 1)
        self.table.setColumnCount(len(reader[0]))
        self.table.setHorizontalHeaderLabels(reader[0])

        for i, row in enumerate(reader[1:]):
            for j, val in enumerate(row):
                self.table.setItem(i, j, QTableWidgetItem(val))

        # UI improvements
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

        self.table.verticalHeader().setVisible(False)