# UK Used-Car Fair Price & Deal Checker
A web application built with Python, Scikit-Learn, and Streamlit that estimates the fair market price of a used car in the UK and tells you if a seller's asking price is a good deal.

## Why I Built This
Buying a second-hand car in the UK makes it hard to tell if a seller's price is actually fair for the car's age, mileage, and engine size. I built this app to give buyers a quick price estimate, a realistic market range, and an instant check on whether a listing is overpriced or a good deal.


## Data & Preprocessing
- Combined 9 separate manufacturer CSV files (Audi, BMW, Ford, Hyundai, Mercedes, Skoda, Toyota, Vauxhall, VW) totaling ~99,000 listings.
- Fixed a column mismatch where one file named road tax `tax(£)` instead of `tax`.
- Cleaned extra whitespace in model names, removed duplicate rows, and filtered out invalid registration years and zero-engine entries for non-electric cars.
- Used `StandardScaler` for numerical columns and `OneHotEncoder` for categorical columns inside a Scikit-Learn `Pipeline`.

## Results (80/20 Train-Test Split)
- **Ridge Regression (Baseline):** MAE = £2,264 | R² = 0.8573
- **Random Forest Regressor:** MAE = £1,373 | R² = 0.9400

## Tools Used
- Python, Pandas, NumPy
- Scikit-Learn, Joblib
- Streamlit

## Running the App Locally
To run this locally, I navigated to the extracted project folder in my terminal and launched the Streamlit app:
```
cd "path/to/uk-used-car-price-predictor"
streamlit run app.py
```
