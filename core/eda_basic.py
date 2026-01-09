# core/eda_basic.py
import pandas as pd
from core.data_loader import data_store

class EdaBasic:
    def __init__(self, df: pd.DataFrame):
        self.df = df

    def summary(self):
        if self.df is None:
            return "No dataset loaded."

        text_summary = []

        # General info
        text_summary.append(f"Dataset shape: {self.df.shape[0]} rows × {self.df.shape[1]} columns\n")

        # Column types
        text_summary.append("Column types:")
        col_types = self.df.dtypes.to_dict()
        for col, dtype in col_types.items():
            text_summary.append(f"  - {col}: {dtype}")
        text_summary.append("")

        # Numeric stats
        numeric_cols = self.df.select_dtypes(include="number")
        if not numeric_cols.empty:
            text_summary.append("Numeric columns summary:")
            desc = numeric_cols.describe().T
            for col in desc.index:
                stats = desc.loc[col]
                text_summary.append(
                    f"  - {col}: mean={stats['mean']:.3f}, std={stats['std']:.3f}, "
                    f"min={stats['min']}, 25%={stats['25%']}, 50%={stats['50%']}, 75%={stats['75%']}, max={stats['max']}"
                )
            text_summary.append("")

        # Categorical summary
        cat_cols = self.df.select_dtypes(include="object")
        if not cat_cols.empty:
            text_summary.append("Categorical columns summary:")
            for col in cat_cols.columns:
                counts = cat_cols[col].value_counts().head(5)
                text_summary.append(f"  - {col}: top 5 values -> {counts.to_dict()}")
            text_summary.append("")

        # Null values
        null_counts = self.df.isnull().sum()
        text_summary.append("Missing values per column:")
        for col, cnt in null_counts.items():
            text_summary.append(f"  - {col}: {cnt} missing")

        return "\n".join(text_summary)


def generate_summary():
    df = data_store.df
    summary_dict = {}  # store key info
    summary_text = ""

    # Example
    summary_dict["shape"] = df.shape
    summary_text += f"Dataset shape: {df.shape[0]} rows × {df.shape[1]} columns\n"

    # numeric column summary
    numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns
    for col in numeric_cols:
        summary_dict[col] = {
            "mean": df[col].mean(),
            "std": df[col].std(),
            "min": df[col].min(),
            "max": df[col].max()
        }
        summary_text += f"{col}: {summary_dict[col]}\n"
    
    data_store.eda_summary = summary_dict

    return summary_dict, summary_text
