from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit, QComboBox, QTextEdit
)
from PySide6.QtCore import Qt
from core.model_trainer import ModelTrainer
from core.data_loader import data_store

class TrainingScreen(QWidget):
    def __init__(self):
        super().__init__()

        self.label_status = QLabel("Load dataset and select features & target.")
        self.label_status.setAlignment(Qt.AlignCenter)

        self.input_features = QLineEdit()
        self.input_features.setPlaceholderText("Enter features (comma-separated)")

        self.input_target = QLineEdit()
        self.input_target.setPlaceholderText("Enter target column")

        self.combo_model = QComboBox()
        self.combo_model.addItems([
            "LinearRegression",
            "RandomForest",
            "DecisionTree",
            "GradientBoosting",
            "KNN",
            "SVR"
        ])


        self.btn_train = QPushButton("Train Model")
        self.btn_train.clicked.connect(self.train_model)

        self.text_metrics = QTextEdit()
        self.text_metrics.setReadOnly(True)

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Features:"))
        layout.addWidget(self.input_features)
        layout.addWidget(QLabel("Target:"))
        layout.addWidget(self.input_target)
        layout.addWidget(QLabel("Select Model:"))
        layout.addWidget(self.combo_model)
        layout.addWidget(self.btn_train)
        layout.addWidget(self.label_status)
        layout.addWidget(self.text_metrics)
        layout.addStretch()

        self.setLayout(layout)

    def train_model(self):
        df = data_store.df
        if df is None:
            self.label_status.setText("No dataset loaded.")
            return

        features_text = self.input_features.text()
        target = self.input_target.text()

        if not features_text or not target:
            self.label_status.setText("Enter features and target column.")
            return

        features = [f.strip() for f in features_text.split(",")]

        try:
            trainer = ModelTrainer(df)
            model_type = self.combo_model.currentText()
            metrics = trainer.train(features, target, model_type)
            save_path = trainer.save_model()
            
            data_store.trained_model = trainer

            metrics_text = "\n".join([f"{k}: {v:.4f}" for k,v in metrics.items()])
            self.text_metrics.setPlainText(metrics_text)
            self.label_status.setText(f"Training complete. Model saved at {save_path}")

        except Exception as e:
            self.label_status.setText(f"Error: {e}")
