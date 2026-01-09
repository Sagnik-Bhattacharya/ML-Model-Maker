# core/eda_visual.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from core.data_loader import data_store
import os
import warnings
warnings.filterwarnings("ignore", category=UserWarning)


# Ensure plots use dark style
plt.style.use('dark_background')

class EdaVisual:
    def __init__(self, df: pd.DataFrame):
        self.df = df

    def numeric_histograms(self, save_dir="plots"):
        """Create histograms for numeric columns"""
        os.makedirs(save_dir, exist_ok=True)
        numeric_cols = self.df.select_dtypes(include="number").columns
        paths = []
        for col in numeric_cols:
            plt.figure(figsize=(5,3))
            sns.histplot(self.df[col], bins=30, kde=True, color="cyan")
            plt.title(f"Histogram: {col}")
            path = os.path.join(save_dir, f"{col}_hist.png")
            plt.savefig(path, bbox_inches='tight')
            plt.close()
            paths.append(path)
        return paths

    def correlation_heatmap(self, save_path="plots/correlation_heatmap.png"):
        numeric_cols = self.df.select_dtypes(include="number")
        if numeric_cols.shape[1] < 2:
            return None
        plt.figure(figsize=(8,6))
        sns.heatmap(numeric_cols.corr(), annot=True, fmt=".2f", cmap="coolwarm")
        plt.title("Correlation Heatmap")
        os.makedirs("plots", exist_ok=True)
        plt.savefig(save_path, bbox_inches='tight')
        plt.close()
        return save_path

def generate_all_plots():
    df = data_store.df
    if df is None:
        return []
    visual = EdaVisual(df)
    hist_paths = visual.numeric_histograms()
    corr_path = visual.correlation_heatmap()
    if corr_path:
        hist_paths.append(corr_path)
    return hist_paths
