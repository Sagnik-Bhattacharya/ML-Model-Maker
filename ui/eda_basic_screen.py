from PySide6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QTextEdit, QLabel
from PySide6.QtCore import Qt
from core.eda_basic import generate_summary
from core.data_loader import data_store

class EDABasicScreen(QWidget):
    def __init__(self):
        super().__init__()

        self.label_status = QLabel("Load a dataset and click 'Run EDA'")
        self.label_status.setAlignment(Qt.AlignCenter)

        self.btn_run = QPushButton("Run Basic EDA")
        self.btn_run.clicked.connect(self.run_eda)

        self.text_area = QTextEdit()
        self.text_area.setReadOnly(True)

        layout = QVBoxLayout()
        layout.addWidget(self.btn_run)
        layout.addWidget(self.label_status)
        layout.addWidget(self.text_area)
        self.setLayout(layout)

    def run_eda(self):
        if data_store.df is None:
            self.label_status.setText("No dataset loaded.")
            self.text_area.clear()
            return

        self.label_status.setText("Running EDA...")

        # Generate summary
        summary_dict, summary_text = generate_summary()

        data_store.eda_summary = summary_dict  # ← store globally for export

        # Display summary in text area
        summary_text = "\n".join(f"{k}: {v}" for k, v in summary_dict.items())
        self.text_area.setPlainText(summary_text)

        self.label_status.setText("EDA complete.")
