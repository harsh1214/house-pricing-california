## 🏠 California Housing Price Prediction

A machine learning web application that predicts **median house prices in California** using the **California Housing Dataset**.  
The model is trained using **RandomForestRegressor**, and the user interface is built with **Streamlit**.

🔗 **Live Demo:**  
https://house-pricing-california.onrender.com/

---

### 📌 Project Overview

This project demonstrates an **end-to-end ML workflow**:
- Exploratory Data Analysis
- Model training with Random Forest
- Model evaluation
- Deployment as an interactive web application

Users can input housing-related features and get a **real-time price prediction**.

---

### 🧠 Model Details

- **Algorithm:** RandomForestRegressor  
- **Dataset:** California Housing Dataset (`sklearn.datasets`)  
- **Why Random Forest?**
  - Handles non-linear relationships well
  - Robust to outliers
  - Strong baseline for tabular regression problems

---

### 🖥️ Tech Stack

- Python
- scikit-learn
- pandas, numpy
- Streamlit (UI)
- Render (Deployment)

---

### 🚀 How to Run Locally

```bash
git clone <repo-url>
cd <repo-name>
pip install -r requirements.txt
streamlit run app.py
```

---

### 📊 Features Used

- Median Income  
- House Age  
- Average Rooms  
- Average Bedrooms  
- Population  
- Average Occupancy  
- Latitude  
- Longitude  

---

### 🎯 Output

- Predicts **median house value**
- Interactive UI for quick experimentation

---

### ⚠️ Notes / Limitations

- Model is trained on historical data (not real-time prices)
- No extensive hyperparameter tuning (baseline Random Forest)
- Intended for learning and demonstration purposes
