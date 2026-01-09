# core/data_cleaner.py
import pandas as pd
from core.data_loader import data_store

class DataCleaner:
    def __init__(self, df: pd.DataFrame):
        self.df = df

    def get_null_report(self):
        null_count = self.df.isnull().sum()
        null_pct = (null_count / len(self.df)) * 100

        report = pd.DataFrame({
            "missing_count": null_count,
            "missing_percent": null_pct
        })

        return report

    def detect_types(self):
        dtype_map = {}

        for col in self.df.columns:
            if pd.api.types.is_numeric_dtype(self.df[col]):
                dtype_map[col] = "numeric"
            elif pd.api.types.is_datetime64_any_dtype(self.df[col]):
                dtype_map[col] = "datetime"
            elif pd.api.types.is_categorical_dtype(self.df[col]):
                dtype_map[col] = "categorical"
            else:
                dtype_map[col] = "text"

        return dtype_map

    def suggest_fixes(self, null_report, type_map):
        suggestions = []

        for col in self.df.columns:
            missing = null_report.loc[col, "missing_percent"]
            col_type = type_map[col]

            if missing == 0:
                suggestions.append("OK")
                continue

            if missing < 10:
                # small missing -> fill values
                if col_type == "numeric":
                    suggestions.append("Fill with mean/median")
                elif col_type in ["text", "categorical"]:
                    suggestions.append("Fill with mode")
                else:
                    suggestions.append("Fill missing values")
            elif missing < 40:
                # moderate missing -> consider imputation
                suggestions.append("Consider imputation or drop rows")
            else:
                # high missing -> drop column
                suggestions.append("Drop column")

        return suggestions

    @staticmethod
    def analyze():
        df = data_store.df
        if df is None:
            return None

        cleaner = DataCleaner(df)

        null_report = cleaner.get_null_report()
        type_map = cleaner.detect_types()
        suggestions = cleaner.suggest_fixes(null_report, type_map)

        # Build final DataFrame
        result = null_report.copy()
        result["dtype"] = [type_map[col] for col in df.columns]
        result["suggestion"] = suggestions

        return result
