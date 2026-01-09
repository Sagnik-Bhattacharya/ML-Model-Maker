from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog
)
from PySide6.QtCore import Qt
from core.data_loader import data_store

class UploadScreen(QWidget):
    def __init__(self):
        super().__init__()

        self.label_info = QLabel("No file loaded.")
        self.label_info.setAlignment(Qt.AlignCenter)

        self.btn_select = QPushButton("Select CSV/XLSX File")
        self.btn_select.clicked.connect(self.open_file_dialog)

        layout = QVBoxLayout()
        layout.addWidget(self.btn_select)
        layout.addWidget(self.label_info)
        layout.addStretch()

        self.setLayout(layout)

    def open_file_dialog(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select Dataset",
            "",
            "Data Files (*.csv *.xlsx *.xls)"
        )

        if file_path:
            try:
                df = data_store.load_file(file_path)
                self.label_info.setText(
                    f"Loaded: {file_path.split('/')[-1]}\n"
                    f"Shape: {df.shape[0]} rows × {df.shape[1]} columns"
                )
            except Exception as e:
                self.label_info.setText(f"Error loading file:\n{e}")
