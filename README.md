# 📦 **ChatGPT vs DeepSeek — AI Platform Recommendation System**

### 🧠 *Binary Classification + End-to-End Streamlit App*

---

## 🚀 **Project Overview**

This project builds a complete **AI Platform Recommendation System** that predicts whether a user should choose **ChatGPT** or **DeepSeek** based on:

* Response speed
* Response accuracy
* User experience score
* Input text length
* Topic category
* Query type
* User type (new/existing)
* Query language

The system uses **Machine Learning (XGBoost)** to learn patterns from **10,000 real platform interaction records**, and then provides a final **platform recommendation** for future users.

A fully functional **Streamlit web app** is included.

---

## 📁 **Dataset Summary**

The dataset contains:

* User queries to both ChatGPT and DeepSeek
* Speed, accuracy & token information
* User satisfaction score
* Query categories (Best Practices, Debugging, Content Creation, etc.)
* Language used
* Technical or non-technical queries
* User type (new vs returning)

**Target variable:**
`AI_Platform → ChatGPT (0), DeepSeek (1)`

Total samples: **10,000**
Final features after encoding: **16**

---

## 🔍 **EDA — Key Insights**

### ⭐ **1. DeepSeek is much faster**

* DeepSeek response speed is significantly lower (faster).
* Speed is the **most dominant factor** (≈80% weight in the model).

### ⭐ **2. DeepSeek accuracy is slightly higher**

* More stable accuracy distribution.
* ChatGPT shows larger variance.

### ⭐ **3. User behavior differences**

* **Technical queries → DeepSeek**
* **Short/simple queries → ChatGPT**
* **Long text & content creation → DeepSeek**
* **New users → ChatGPT**

### ⭐ **4. User experience scores**

* DeepSeek users report **higher and more stable ratings**.
* ChatGPT users show more inconsistency.

---

## 🤖 **Modeling**

### **Algorithms Trained**

* Logistic Regression
* Decision Tree
* Random Forest
* Gradient Boosting
* **XGBoost (Best Model)**

### **Train/Test Split**

* 80% training
* 20% testing
* Stratified split

### **Feature Scaling**

Scaled numeric columns:

* Response Speed
* Accuracy
* Experience Score
* Input Length

### **Performance Metrics**

| Model               | Accuracy | Precision | Recall   | F1       | AUC      |
| ------------------- | -------- | --------- | -------- | -------- | -------- |
| Logistic Regression | 1.00     | 1.00      | 1.00     | 1.00     | 1.00     |
| Decision Tree       | 1.00     | 1.00      | 1.00     | 1.00     | 1.00     |
| Random Forest       | 1.00     | 1.00      | 1.00     | 1.00     | 1.00     |
| Gradient Boosting   | 0.999    | 0.998     | 1.00     | 0.999    | 1.00     |
| **XGBoost**         | **1.00** | **1.00**  | **1.00** | **1.00** | **1.00** |

---

## 🔥 **Final Model: XGBoost Classifier**

Chosen because:

* Highest stability
* Best generalization
* Best performance on non-linear relationships
* Handles one-hot encoded features efficiently

**Saved files:**

* `best_model.pkl`
* `scaler.pkl`
* `model_columns.json`

---

## 🎯 **Top Feature Importances**

| Feature                 | Importance |
| ----------------------- | ---------- |
| **Response Speed**      | **0.788**  |
| User Experience Score   | 0.071      |
| New User                | 0.036      |
| Topic: Content Creation | 0.020      |
| Input Length            | 0.020      |
| Accuracy                | 0.019      |
| Topic: Education        | 0.018      |

**Insight:**
⚡ Speed alone contributes nearly **80%** to platform choice.
Users strongly prefer the **faster** platform.

---

## 🧪 **Future User Prediction System**

The project includes:

### **✔ CLI Q&A Prediction System**

User answers 6 simple questions → gets recommendation.

### **✔ Streamlit Web App**

Topic selection
Language selection
Technical / non-technical
Automatic prediction using XGBoost

Final output:

```
🔮 Recommended Platform: ChatGPT
```

or

```
🔮 Recommended Platform: DeepSeek
```

---

## 📌 **Tool Used**

* Python
* Pandas
* NumPy
* Scikit-Learn
* XGBoost
* Matplotlib / Seaborn
* Streamlit

---

## 🏁 **Conclusion**

This project delivers a complete **end-to-end AI Platform Recommendation System**:

* Full EDA
* Machine Learning modeling
* Feature importance
* Final XGBoost classifier
* Future-user prediction pipeline
* Live Streamlit app

The system predicts whether a user should choose **ChatGPT** or **DeepSeek**, based entirely on observed user behavior patterns.

---