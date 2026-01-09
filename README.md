# ML Model Maker

A **desktop application** for data analysis, visualization, and machine learning model training — all in one place. Built with **Python** and **PySide6**, it allows users to load datasets, perform **EDA**, train multiple ML models, and export results seamlessly.

---

## Features

* **Dataset Upload**: Load CSV/XLSX datasets easily.
* **Basic EDA**: Generate textual summaries of your data.
* **Visual EDA**: Create plots for numeric and categorical columns.
* **ML Model Training**: Train multiple regression models:

  * Linear Regression
  * Random Forest
  * Decision Tree
  * Gradient Boosting
  * K-Nearest Neighbors
  * Support Vector Regression
* **Export Functionality**: Save trained models, EDA summary, and plots.

---

## Tech Stack

* **Python 3.8+**
* **PySide6** – Desktop GUI
* **pandas** – Data handling
* **scikit-learn** – Machine learning models
* **matplotlib** & **seaborn** – Data visualization
* **joblib** – Model serialization

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Sagnik-Bhattacharya/ml-model-maker.git
cd ml-model-maker
```

2. Create a virtual environment and activate it:

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

> **requirements.txt** example:

```
PySide6
pandas
scikit-learn
matplotlib
seaborn
joblib
openpyxl
```

---

## Usage

Run the application:

```bash
python app.py
```

**Workflow:**

1. **Upload Dataset** – Select your CSV/XLSX file.
2. **Basic EDA** – View a textual summary of your dataset.
3. **Visual EDA** – Generate plots to understand data distributions.
4. **Train Model** – Choose features, target, and model type, then train.
5. **Export** – Save the trained model, EDA summary, and plots.

---

## Project Structure

```
ml-model-maker/
├─ app.py                     # Main application entry
├─ ui/                        # GUI screens
│  ├─ main_window.py
│  ├─ upload_screen.py
│  ├─ eda_basic_screen.py
│  ├─ eda_visual_screen.py
│  ├─ training_screen.py
│  └─ export_screen.py
├─ core/                      # Core functionality
│  ├─ data_loader.py
│  ├─ data_cleaner.py
│  ├─ eda_basic.py
│  ├─ eda_visual.py
│  ├─ model_trainer.py
│  ├─ evaluator.py
│  └─ exporter.py
├─ utils/                     # Helper utilities
│  ├─ plotting.py
│  ├─ preprocessing.py
│  └─ helpers.py
├─ models/                    # Saved models
│  └─ saved/
└─ assets/                    # Theme files, icons
```

---

## Notes

* Supports datasets with **numeric and categorical columns**.
* Handles **missing values** automatically during preprocessing.
* Visualizations saved in `EDA Visual` screen can be exported for reports.
* Models are saved as **joblib `.pkl` files**.

---

