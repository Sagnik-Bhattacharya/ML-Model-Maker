from PySide6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QScrollArea, QSizePolicy
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from core.eda_visual import generate_all_plots
from core.data_loader import data_store
import warnings
import os
warnings.filterwarnings("ignore", category=UserWarning)

class EDAVisualScreen(QWidget):
    def __init__(self):
        super().__init__()

        self.label_status = QLabel("Click 'Run Visual EDA' to generate plots")
        self.label_status.setAlignment(Qt.AlignCenter)

        self.btn_run = QPushButton("Run Visual EDA")
        self.btn_run.clicked.connect(self.run_eda)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)

        self.plot_container = QWidget()
        self.plot_layout = QVBoxLayout()
        self.plot_container.setLayout(self.plot_layout)

        self.scroll.setWidget(self.plot_container)

        layout = QVBoxLayout()
        layout.addWidget(self.btn_run)
        layout.addWidget(self.label_status)
        layout.addWidget(self.scroll)
        self.setLayout(layout)

    def run_eda(self):
        if data_store.df is None:
            self.label_status.setText("No dataset loaded.")
            return

        self.label_status.setText("Generating plots...")

        # Clear previous plots
        for i in reversed(range(self.plot_layout.count())):
            self.plot_layout.itemAt(i).widget().deleteLater()

        # Generate plots
        plot_paths = generate_all_plots()

        if not plot_paths:
            self.label_status.setText("No numeric columns found.")
            return

        # Display plots
        for path in plot_paths:
            label = QLabel()
            pixmap = QPixmap(path)
            label.setPixmap(pixmap)
            label.setAlignment(Qt.AlignCenter)
            label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
            self.plot_layout.addWidget(label)

        # Save the directory globally for export
        data_store.eda_plots_dir = os.path.dirname(plot_paths[0])

        self.label_status.setText("Visual EDA complete.")
