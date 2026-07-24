# 🌳 Customer Purchase Prediction using Decision Tree

A machine learning web application that predicts whether a customer will purchase a product based on their **Age** and **Salary**, powered by a **Decision Tree Classifier** and served through an interactive **Streamlit** interface.


---

## 📌 Project Overview

This project demonstrates a complete, end-to-end machine learning workflow:

1. **Load** the customer dataset
2. **Explore** and preprocess the data
3. **Train** a Decision Tree Classifier
4. **Evaluate** model performance
5. **Save** the trained model with Joblib
6. **Deploy** predictions through an interactive Streamlit web app

It's designed to be a clear, beginner-friendly reference for building and shipping a simple classification model as a usable application.

---

## 🚀 Features

- 🌳 Decision Tree Classifier for binary classification
- 📊 Real-time customer purchase prediction
- 🖥️ Clean, interactive Streamlit UI
- 💾 Pre-trained model persisted with Joblib for fast inference
- 📈 Beginner-friendly, well-structured ML project layout

---

## 🛠️ Technologies Used

| Category | Tools |
|---|---|
| Language | Python |
| Data Handling | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Model Persistence | Joblib |
| Web Interface | Streamlit |

---

## 📂 Project Structure

```
Customer-Purchase-Prediction/
│
├── app.py                     # Streamlit web application
├── README.md                  # Project documentation
├── requirements.txt           # Project dependencies
│
├── data/
│   └── customer_data.csv      # Raw dataset
│
├── models/
│   └── decision_tree_model.pkl  # Trained model artifact
│
└── src/
    └── train.py                # Model training script
```

---

## 📊 Dataset

**Features:**
- `Age` — customer's age
- `Salary` — customer's estimated salary

**Target:**
- `Purchased`
  - `0` → Not Purchased
  - `1` → Purchased

---

## 🤖 Machine Learning Approach

The model uses a **Decision Tree Classifier** to learn patterns from historical customer data (age and salary) and predict the likelihood of a purchase decision. Decision trees were chosen for their interpretability and strong baseline performance on structured, low-dimensional data like this.

---

## 🖥️ Streamlit Web Application

The app provides a simple, guided prediction experience:

1. Enter **Age**
2. Enter **Salary**
3. Click **Predict**
4. Instantly view whether the customer is likely to purchase

---

## ▶️ Getting Started

### Prerequisites
- Python 3.9 or higher
- pip

### Installation

Clone the repository:
```bash
git clone https://github.com/<Durgaprasad-offcl>/Customer-Purchase-Prediction.git
cd Customer-Purchase-Prediction
```

Install the dependencies:
```bash
pip install -r requirements.txt
```

### Run the Application

```bash
python -m streamlit run app.py
```

The app will open automatically in your default browser at `http://localhost:8501`.

### (Optional) Retrain the Model

```bash
python src/train.py
```

This regenerates `models/decision_tree_model.pkl` using the dataset in `data/customer_data.csv`.

---

## 📈 Future Improvements

- Incorporate additional customer features (e.g., gender, browsing history)
- Compare Decision Tree performance against Random Forest and other classifiers
- Display prediction probability/confidence alongside the result
- Deploy the app publicly on Streamlit Community Cloud

---

## 👨‍💻 Author

**Durga Prasad**
B.Tech Data Science Student
Python | SQL | Machine Learning | Streamlit

---

⭐ If you find this project useful, consider giving it a star!
