# Mining-Quality-Prediction
# Mining Quality Prediction (`% Silica Concentrate`)

## Project Overview
This project builds a machine learning workflow in Python to estimate **% Silica Concentrate** in an iron ore froth flotation process using historical industrial sensor and process measurements, supporting earlier concentrate quality monitoring alongside laboratory testing.

## Links
- **Live Streamlit Application:** https://mining-quality-prediction-dnbuycn3r8dejpancosoc9.streamlit.app/
- **GitHub Repository:** https://github.com/MeeraOmar18/Mining-Quality-Prediction/tree/bb56e48fbd4a159814373b9ec6f047656cdcbca9
- **Project Notebook:** `CDS4003.ipynb`

## Dataset Information
- **Dataset:** Quality Prediction in a Mining Process (`MiningProcess_Flotation_Plant_Database.csv`)
- **Source:** Kaggle (Publisher: EduardoMagalhãesOliveira)
- **Size:** Approximately 737,453 records and 24 original columns (March–September 2017)
- **Target Variable:** `% Silica Concentrate`
- **License:** Reported as CC0 Public Domain (confirmation required)

## Repository Structure
- `CDS4003.ipynb` – Data cleaning, exploratory data analysis (EDA), feature engineering, model training, hyperparameter tuning, and evaluation.
- `app.py` – Interactive Streamlit web application for real-time silica concentration prediction and impurity quality tier classification.
- `requirements.txt` – Python dependencies needed to run the application.
- `best_model.pkl`, `feature_names.pkl`, `default_values.pkl` – Saved trained model and inference artifacts.
- `README.md` – Project documentation.

## How to Run
Install the required libraries from `requirements.txt` and run `streamlit run app.py` to launch the interactive application locally, or open the live app directly via the Streamlit link above.

## Team Members & Contributions
- **Meera Omar** – Model development, Streamlit deployment, and GitHub repository setup.
- **Fatma Abdulla** – Data collection, data cleaning, and exploratory data analysis/visualization.
- **Nada Abdulla** – Problem formulation, feature engineering, and model evaluation/reporting.
