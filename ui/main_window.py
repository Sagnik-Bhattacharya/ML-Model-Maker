# ui/main_window.py
from PySide6.QtWidgets import (
    QWidget, QMainWindow, QPushButton, QVBoxLayout,
    QHBoxLayout, QStackedWidget, QLabel, QSizePolicy
)
from PySide6.QtCore import Qt

from ui.upload_screen import UploadScreen
from ui.cleaning_screen import CleaningScreen
from ui.eda_basic_screen import EDABasicScreen
from ui.eda_visual_screen import EDAVisualScreen
from ui.training_screen import TrainingScreen
from ui.export_screen import ExportScreen

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("ML Model Maker")
        self.setMinimumSize(1200, 700)

        self._init_ui()

    def _init_ui(self):
        container = QWidget()
        layout = QHBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)

        # ----- Sidebar -----
        sidebar = QWidget()
        sidebar.setFixedWidth(180)
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(0, 0, 0, 0)

        # Buttons in sidebar
        self.buttons = {
            "Upload": QPushButton("Upload Data"),
            "Cleaning": QPushButton("Cleaning"),
            "EDA Basic": QPushButton("Basic EDA"),
            "EDA Visual": QPushButton("Visual EDA"),
            "Training": QPushButton("Training"),
            "Export": QPushButton("Export")
        }

        for name, btn in self.buttons.items():
            btn.setCursor(Qt.PointingHandCursor)
            btn.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
            btn.clicked.connect(lambda checked, n=name: self.switch_screen(n))
            sidebar_layout.addWidget(btn)

        sidebar_layout.addStretch()

        # ----- Main Area -----
        self.stack = QStackedWidget()

        self.screens = {
            "Upload": UploadScreen(),
            "Cleaning": CleaningScreen(),
            "EDA Basic": EDABasicScreen(),
            "EDA Visual": EDAVisualScreen(),
            "Training": TrainingScreen(),
            "Export": ExportScreen()
        }

        for screen in self.screens.values():
            self.stack.addWidget(screen)

        layout.addWidget(sidebar)
        layout.addWidget(self.stack)

        self.setCentralWidget(container)

        # Default screen
        self.switch_screen("Upload")

    def switch_screen(self, name):
        idx = list(self.screens.keys()).index(name)
        self.stack.setCurrentIndex(idx)
