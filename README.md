# 🏠 Bengaluru House Price Prediction

This is a **Machine Learning + Django Web App** that predicts house prices in Bengaluru based on:
- Square footage
- Number of bedrooms (BHK)
- Number of bathrooms
- Location

The project includes **data preprocessing, model training, and deployment** as a web app.

---

## ✨ Features
✅ Predict house prices using a trained ML model  
✅ Clean & simple Django-powered web interface  
✅ Location dropdown auto-populated from dataset  
✅ Modern UI with custom CSS styling  
✅ Exported ML model & feature columns for reuse  

---

## 🛠️ Tech Stack
- **Backend**: Django, Python  
- **Frontend**: HTML, CSS (vanilla)  
- **Machine Learning**: Scikit-learn (Linear Regression, Decision Trees, Lasso)  
- **Dataset**: Bengaluru House Prices dataset (CSV)  

---

## 📊 Dataset
The dataset contains housing data from Bengaluru with columns like:
- `area_type` (super built-up, plot area, etc.)
- `availability`  
- `size` (2 BHK, 3 BHK, etc.)  
- `bath` (number of bathrooms)  
- `total_sqft`  
- `price`  

### Preprocessing Steps
- Removed unused columns (`area_type`, `availability`, `society`, `balcony`)  
- Converted `size` → BHK (integer)  
- Handled missing values  
- Cleaned and standardized `total_sqft` (e.g., ranges like `1133-1384`, unit conversions)  
- Removed outliers using business logic (`sqft/BHK < 300`, inconsistent price/sqft, abnormal bathroom counts)  
- One-hot encoded categorical `location`  

---

## 🤖 Model Training
- **Algorithms tried**: Linear Regression, Lasso, Decision Tree  
- Used **GridSearchCV** + cross-validation to compare models  
- Best model stored as `banglore_home_prices_model.pickle`  
- Feature columns stored in `columns.json`  

## 🖼️ Screenshots
<img width="800" alt="App Screenshot" src="https://github.com/user-attachments/assets/7d16e1d8-2eb7-45b5-ac58-0bc74c7cd952" />

---

## 🎥 Demo
[![Demo Video](https://img.shields.io/badge/Watch-Demo-red?logo=google-drive&style=for-the-badge)](https://drive.google.com/file/d/12qSNf-AZLqCLGrhpRaLsnqTYn5qMeS-n/view?usp=sharing)


