# core/exporter.py
import os
import joblib
import json
import shutil

class Exporter:
    def __init__(self, model_pipeline=None, eda_summary=None, eda_plots_dir=None):
        """
        model_pipeline: trained sklearn Pipeline
        eda_summary: dict from eda_basic.py
        eda_plots_dir: path to directory containing plots
        """
        self.model_pipeline = model_pipeline
        self.eda_summary = eda_summary
        self.eda_plots_dir = eda_plots_dir

    def export_model(self, save_path="exports/model.pkl"):
        if self.model_pipeline is None:
            raise ValueError("No trained model to export.")
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        joblib.dump(self.model_pipeline, save_path)
        return save_path

    def export_summary(self, save_path="exports/eda_summary.json"):
        if self.eda_summary is None:
            raise ValueError("No EDA summary to export.")
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        with open(save_path, "w", encoding="utf-8") as f:
            json.dump(self.eda_summary, f, ensure_ascii=False, indent=4)
        return save_path

    def export_plots(self, save_dir="exports/plots"):
        if self.eda_plots_dir is None or not os.path.exists(self.eda_plots_dir):
            raise ValueError("No EDA plots to export.")
        os.makedirs(save_dir, exist_ok=True)
        for file_name in os.listdir(self.eda_plots_dir):
            src_path = os.path.join(self.eda_plots_dir, file_name)
            dst_path = os.path.join(save_dir, file_name)
            shutil.copy(src_path, dst_path)
        return save_dir
