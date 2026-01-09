from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QCheckBox
)
from PySide6.QtCore import Qt
from core.exporter import Exporter
from core.data_loader import data_store
import os

class ExportScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.label_status = QLabel("Select what to export:")
        self.label_status.setAlignment(Qt.AlignCenter)

        self.chk_model = QCheckBox("Trained Model")
        self.chk_summary = QCheckBox("EDA Summary")
        self.chk_plots = QCheckBox("EDA Plots")
        self.btn_export = QPushButton("Export")
        self.btn_export.clicked.connect(self.export_all)

        layout = QVBoxLayout()
        layout.addWidget(self.label_status)
        layout.addWidget(self.chk_model)
        layout.addWidget(self.chk_summary)
        layout.addWidget(self.chk_plots)
        layout.addWidget(self.btn_export)
        layout.addStretch()
        self.setLayout(layout)

    def export_all(self):
        export_dir = QFileDialog.getExistingDirectory(self, "Select Export Directory")
        if not export_dir:
            self.label_status.setText("Export cancelled.")
            return

        messages = []
        try:
            # Fetch trained model from data_store
            trainer = data_store.trained_model
            if self.chk_model.isChecked():
                if trainer is None:
                    raise ValueError("No trained model available.")
                path = trainer.save_model(os.path.join(export_dir, "model.pkl"))
                messages.append(f"Model exported: {path}")

            if self.chk_summary.isChecked():
                if data_store.eda_summary is None:
                    raise ValueError("No EDA summary available.")
                path = Exporter(data_store.eda_summary).export_summary(
                    os.path.join(export_dir, "eda_summary.json")
                )
                messages.append(f"Summary exported: {path}")

            if self.chk_plots.isChecked():
                if data_store.eda_plots_dir is None:
                    raise ValueError("No EDA plots available.")
                path = Exporter(eda_plots_dir=data_store.eda_plots_dir).export_plots(
                    os.path.join(export_dir, "plots")
                )
                messages.append(f"Plots exported: {path}")

            self.label_status.setText("\n".join(messages))

        except Exception as e:
            self.label_status.setText(f"Export failed: {e}")

