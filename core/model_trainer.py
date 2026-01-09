# core/model_trainer.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.tree import DecisionTreeRegressor
from sklearn.neighbors import KNeighborsRegressor
from sklearn.svm import SVR
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np
from core.data_loader import data_store
import joblib
import os

class ModelTrainer:
    def __init__(self, df: pd.DataFrame):
        self.df = df
        self.model = None
        self.X_train, self.X_test, self.y_train, self.y_test = None, None, None, None

    def train(self, features, target, model_type="LinearRegression"):
        if self.df is None:
            raise ValueError("No dataset loaded.")

        X = self.df[features]
        y = self.df[target]

        # Convert categorical features
        X = pd.get_dummies(X, drop_first=True)

        # Train-test split
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )

        # Select model
        model_map = {
            "LinearRegression": LinearRegression(),
            "RandomForest": RandomForestRegressor(n_estimators=100, random_state=42),
            "DecisionTree": DecisionTreeRegressor(random_state=42),
            "GradientBoosting": GradientBoostingRegressor(random_state=42),
            "KNN": KNeighborsRegressor(),
            "SVR": SVR(),
        }

        if model_type not in model_map:
            raise ValueError(f"Unsupported model type: {model_type}")

        self.model = model_map[model_type]

        # Train
        self.model.fit(self.X_train, self.y_train)

        # Evaluate
        y_pred = self.model.predict(self.X_test)
        metrics = {
            "MAE": mean_absolute_error(self.y_test, y_pred),
            "MSE": mean_squared_error(self.y_test, y_pred),
            "RMSE": np.sqrt(mean_squared_error(self.y_test, y_pred)),
            "R2": r2_score(self.y_test, y_pred)
        }

        return metrics

    def save_model(self, save_path="models/saved/model.pkl"):
        if self.model is None:
            raise ValueError("No trained model to save.")
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        joblib.dump(self.model, save_path)
        return save_path
