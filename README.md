# 📩 SMS Spam Classification using Machine Learning

This project is a **Machine Learning–based SMS Spam Classification system** that predicts whether a given SMS message is **Spam** or **Ham (Not Spam)**.  
The system uses **Naive_Bayes(MultinomialNB)** techniques and a trained machine learning model, deployed using a **Streamlit**.

---

## 🚀 Project Overview

Spam messages are a major issue in digital communication. This project automatically classifies SMS messages using text preprocessing, feature extraction, and machine learning.

The project includes:
- Data preprocessing and model training (Jupyter Notebook)
- Saved ML model and vectorizer
- Flask-based web interface for prediction

## 📂 Project Structure

```text
sms-spam-classifier/
│
├── app.py                 # Flask web application
├── main.ipynb             # Data preprocessing & model training
├── spam.csv               # Original dataset
├── spam_utf8.csv          # UTF-8 encoded dataset
├── model.pkl              # Trained machine learning model
├── vectorizer.pkl         # TF-IDF vectorizer
└── README.md              # Project documentation

```
## 📊 Dataset Information

- Dataset Name: SMS Spam Collection
- Total Records: 5,572
- Labels:
  - `ham` → Normal SMS
  - `spam` → Spam SMS

The dataset was converted to UTF-8 encoding to avoid encoding issues.

---

## 🧠 Machine Learning Pipeline

1. Load SMS dataset
2. Text cleaning & preprocessing
3. Feature extraction using **TF-IDF Vectorizer**
4. Train classification model
5. Save model and vectorizer using Pickle
6. Load model in Streamlit app for predictions

---

## ⚙️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Flask
- Jupyter Notebook

---
## 🖥️ Application Usage

1. Enter an SMS message into the input field  
2. Click on **Predict**  
3. The system will display one of the following results:
   - ✅ **Ham (Not Spam)**
   - 🚫 **Spam**

---

## 📈 Model Files

- **model.pkl** → Contains the trained machine learning classification model  
- **vectorizer.pkl** → Contains the TF-IDF vectorizer used for text transformation  

These files are loaded directly by the Flask application during runtime for prediction.

---

## 🚀 Future Enhancements

- Improve accuracy using deep learning models (LSTM / BERT)
- Add a better user interface using Bootstrap
- Deploy the application on cloud platforms
- Add REST API support for external integration

---

## 👨‍💻 Author

**Ashok Sankhla**  
Computer Science Engineering (AI)  
Machine Learning & Data Science Enthusiast



