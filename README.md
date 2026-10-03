# SalesML — Django Sales Analytics & ML Prediction System

## Project overview
A complete Django web application built around the supplied `Sales_transactions_2022_2025.csv` dataset. It provides:
- User registration, login, logout and protected pages
- Sales analytics dashboard
- Interactive prediction form using a trained Random Forest regression pipeline
- Prediction history stored in the Django database
- Admin interface for users and prediction records
- ML training/evaluation notebook
- Reusable trained model (`ml/sales_amount_model.joblib`)
- CSV dataset and final project report

## ML target
**Sales_Amount** regression.

Final model: Random Forest Regressor with preprocessing:
- Numeric median imputation
- Categorical most-frequent imputation
- One-hot encoding with unknown-category handling
- Date-derived month and weekday features

Hold-out evaluation (80/20, random_state=42):
- MAE: 11.60
- RMSE: 76.76
- R²: 0.9923

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate        # Linux/macOS
# .venv\Scripts\activate       # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/

Optional dataset import for richer dashboard data:
```bash
python manage.py import_sales
```

## Main URLs
- `/` Dashboard
- `/predict/` ML prediction
- `/history/` Prediction history
- `/accounts/login/` Login
- `/accounts/register/` Registration
- `/admin/` Django admin

## Video
Record the final demonstration directly from this application. Keep your face visible throughout, show the browser and explain the Django structure, authentication, database records, ML model, prediction result and dashboard.
# Sales-ML-django-
