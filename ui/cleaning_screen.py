from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QPushButton, QLabel,
    QTableWidget, QTableWidgetItem
)
from PySide6.QtCore import Qt
from core.data_cleaner import DataCleaner
from core.data_loader import data_store

class CleaningScreen(QWidget):
    def __init__(self):
        super().__init__()

        self.label_status = QLabel("Load a dataset first.")
        self.label_status.setAlignment(Qt.AlignCenter)

        self.btn_analyze = QPushButton("Analyze Cleaning Needs")
        self.btn_analyze.clicked.connect(self.run_analysis)

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Column", "Dtype", "Missing %", "Suggestion"])
        self.table.setVisible(False)

        layout = QVBoxLayout()
        layout.addWidget(self.btn_analyze)
        layout.addWidget(self.label_status)
        layout.addWidget(self.table)
        layout.addStretch()

        self.setLayout(layout)

    def run_analysis(self):
        df = data_store.df
        if df is None:
            self.label_status.setText("No dataset loaded.")
            return

        self.label_status.setText("Analyzing...")
        result = DataCleaner.analyze()

        if result is None:
            self.label_status.setText("Failed to analyze data.")
            return

        self.populate_table(result)
        self.label_status.setText("Analysis complete.")
        self.table.setVisible(True)

    def populate_table(self, result_df):
        self.table.setRowCount(len(result_df))

        for row, col_name in enumerate(result_df.index):
            dtype = result_df.loc[col_name, "dtype"]
            miss = round(result_df.loc[col_name, "missing_percent"], 2)
            sugg = result_df.loc[col_name, "suggestion"]

            self.table.setItem(row, 0, QTableWidgetItem(str(col_name)))
            self.table.setItem(row, 1, QTableWidgetItem(str(dtype)))
            self.table.setItem(row, 2, QTableWidgetItem(f"{miss}%"))
            self.table.setItem(row, 3, QTableWidgetItem(str(sugg)))

        self.table.resizeColumnsToContents()
