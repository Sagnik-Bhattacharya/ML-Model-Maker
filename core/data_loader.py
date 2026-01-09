# core/data_loader.py
import pandas as pd

class DataStore:
    def __init__(self):
        self.df = None
        self.filename = None
        self.trained_model = None  # ← add this
        self.eda_summary = None
        self.eda_plots_dir = None
        
    def load_file(self, path: str):
        if path.endswith(".csv"):
            self.df = pd.read_csv(path)
        elif path.endswith(".xlsx") or path.endswith(".xls"):
            self.df = pd.read_excel(path, engine="openpyxl")
        else:
            raise ValueError("Unsupported file type")

        self.filename = path
        return self.df

# Global singleton instance
data_store = DataStore()
