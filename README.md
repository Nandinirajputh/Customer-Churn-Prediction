# 📊 Customer Churn Prediction

A Machine Learning project that predicts whether a telecom customer is likely to **stay** or **churn** based on customer demographics, account information, and subscribed services.

---

## 🚀 Project Overview

Customer churn is one of the biggest challenges for telecom companies. This project uses Machine Learning to identify customers who are likely to leave the service, helping businesses take preventive actions and improve customer retention.

---

## ✨ Features

- 📂 Data preprocessing and cleaning
- 📈 Exploratory Data Analysis (EDA)
- 📊 Data visualization using Matplotlib & Seaborn
- 🤖 Multiple Machine Learning models
- 📉 Model comparison
- 🌐 Streamlit web application for predictions
- 💾 Saved trained model using Joblib

---

## 📁 Dataset

**Dataset:** Telco Customer Churn Dataset

- Total Records: **7043**
- Features: **20**
- Target Variable: **Churn (Yes / No)**

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Streamlit
- Joblib

---

## 🤖 Machine Learning Models

The following models were trained and evaluated:

- Logistic Regression
- Random Forest ⭐
- XGBoost

## 🤖 Machine Learning Models

The following models were trained and evaluated:

- Logistic Regression ⭐
- Random Forest
- XGBoost

### 📊 Model Performance

| Model | Accuracy |
|--------|---------:|
| Logistic Regression | **81.69%** |
| Random Forest | **79.56%** |
| XGBoost | **79.21%** |

**🏆 Best Model:** Logistic Regression (81.69%)

---

## 📌 Important Features

The most influential features affecting customer churn are:

- Total Charges
- Monthly Charges
- Tenure
- Contract Type
- Payment Method
- Online Security
- Tech Support

---

## 📂 Project Structure

```text
Customer-Churn-Prediction/
│
├── app/
│   └── app.py
│
├── Dataset/
│   └── WA_Fn-UseC_-Telco-Customer-Churn.csv
│
├── models/
│   └── churn_model.pkl
│
├── notebooks/
│   └── churn_prediction.ipynb
│
├── images/
│
├── README.md
└── requirements.txt
```

---

## ▶️ How to Run

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Customer-Churn-Prediction.git
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the Application

```bash
streamlit run app/app.py
```

---

## 📸 Project Workflow

- Load Dataset
- Data Cleaning
- Data Preprocessing
- Exploratory Data Analysis
- Feature Encoding
- Model Training
- Model Evaluation
- Model Comparison
- Save Best Model
- Deploy with Streamlit

---

## 🎯 Results

- Successfully built a Customer Churn Prediction model.
- Compared three Machine Learning algorithms.
- Random Forest achieved the highest accuracy (**79.25%**).
- Developed a Streamlit web application for real-time predictions.

---

## 🔮 Future Improvements

- Hyperparameter tuning
- SMOTE for class imbalance
- Cross-validation
- Cloud deployment
- Real-time database integration

---

## 👩‍💻 Author

**Nandini Rajputh**

Artificial Intelligence & Machine Learning Student

---

⭐ If you found this project helpful, consider giving this repository a star!