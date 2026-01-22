<h3 align="center"><b>SPAM EMAIL DETECTION USING NAIVE BAYES</b></h3>

<p align="center"><b>An intelligent machine learning system that automatically classifies emails as spam or legitimate using Naive Bayes algorithms with 97.7% accuracy.</b></p>

<br>

###### **PROJECT OVERVIEW**

Spam emails are a major issue in modern email communication. This project implements a Spam Email Detection System using Naive Bayes classifiers to automatically classify emails as Spam or Ham (Not Spam) based on their textual content.

The system uses text preprocessing, feature extraction techniques, and machine learning models to achieve accurate spam detection. The project also demonstrates real-world usage, model evaluation, and model persistence.

<br>

###### **OBJECTIVES**

• Apply Naive Bayes for text classification.

• Preprocess email text using tokenization, stopword removal, and text normalization.

• Extract features using Bag of Words (BoW) and TF-IDF techniques.

• Implement and compare Multinomial Naive Bayes and Gaussian Naive Bayes.

• Evaluate models using accuracy, precision, recall, and F1-score.

• Demonstrate real-time spam detection on unseen emails.

<br>

###### **DATASET**

• **Dataset Name:** SMS Spam Collection

• **Total Messages:** 5,572

• **Classes:**

- Ham (Not Spam)
- Spam

• **The dataset is stored in:** `data/email_data.xlsx`

<br>

###### **BUILT WITH**

<div align="left">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" /><div></div>
  <img src="https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter" /><div></div>
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas" /><div></div>
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" /><div></div>
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" alt="scikit-learn" /><div></div>
  <img src="https://img.shields.io/badge/Matplotlib-11557c?style=for-the-badge&logo=python&logoColor=white" alt="Matplotlib" /><div></div>
  <img src="https://img.shields.io/badge/Seaborn-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Seaborn" /><div></div>
  <img src="https://img.shields.io/badge/NLTK-154f3c?style=for-the-badge&logo=python&logoColor=white" alt="NLTK" />
</div>

<br>

###### **FEATURE EXTRACTION**

Two feature extraction techniques were implemented:

• **Bag of Words (BoW)** using `CountVectorizer`

• **TF-IDF** using `TfidfVectorizer`

<br>

###### **MODELS IMPLEMENTED**

**Multinomial Naive Bayes**

• Used with Bag of Words features

• Best suited for discrete word count data

**Gaussian Naive Bayes**

• Used with TF-IDF features

• Included for performance comparison

<br>

###### **COMPLETE PIPELINE**

```
┌─────────────────────────────────────────────────────────────┐
│                    1. Data Loading                          │
│              Load 5,572 emails from dataset                 │
└──────────────────────┬──────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────────┐
│                 2. Text Preprocessing                       │
│   • Convert to lowercase                                    │
│   • Remove special characters & digits                      │
│   • Remove stop words (the, is, and, etc.)                  │
│   • Tokenization                                            │
└──────────────────────┬──────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────────┐
│                3. Feature Extraction                        │
│   • Bag of Words (BoW): Word frequency counting             │
│   • TF-IDF: Term importance weighting                       │
│   • Max Features: 3,000 most important words                │
└──────────────────────┬──────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────────┐
│                  4. Train-Test Split                        │
│   Training: 4,456 emails (80%)                              │
│   Testing: 1,115 emails (20%)                               │
│   Strategy: Stratified (maintains spam/ham ratio)           │
└──────────────────────┬──────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────────┐
│                   5. Model Training                         │
│   • Multinomial Naive Bayes (with BoW)                      │
│   • Gaussian Naive Bayes (with TF-IDF)                      │
└──────────────────────┬──────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────────┐
│                   6. Evaluation                             │
│   • Accuracy, Precision, Recall, F1-Score                   │
│   • Confusion Matrix                                        │
│   • ROC Curve & AUC                                         │
└──────────────────────┬──────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────────┐
│              7. Real-world Testing                          │
│   Test on unseen emails for production readiness            │
└─────────────────────────────────────────────────────────────┘
```

<br>

###### **MODEL EVALUATION**

The models were evaluated using:

• Accuracy

• Precision

• Recall

• F1-Score

• Confusion Matrix

• ROC Curve

<br>

###### **PERFORMANCE SUMMARY**

| Model                             | Feature Extraction     | Accuracy         | Precision        | Recall           | F1-Score         |
| --------------------------------- | ---------------------- | ---------------- | ---------------- | ---------------- | ---------------- |
| **Multinomial Naive Bayes** | **Bag of Words** | **97.68%** | **93.66%** | **88.67%** | **91.10%** |
| Gaussian Naive Bayes              | TF-IDF                 | 85.83%           | 48.48%           | 85.33%           | 61.84%           |

**Conclusion:** Multinomial Naive Bayes outperformed Gaussian Naive Bayes and was selected for real-time spam detection.

<br>

###### **DETAILED CLASSIFICATION REPORT**

```
              precision    recall  f1-score   support

         ham       0.98      0.99      0.99       965
        spam       0.94      0.89      0.91       150

    accuracy                           0.98      1115
   macro avg       0.96      0.94      0.95      1115
weighted avg       0.98      0.98      0.98      1115
```

<br>

###### **WHAT THESE METRICS MEAN**

| Metric              | Explanation                                        | Our Score |
| ------------------- | -------------------------------------------------- | --------- |
| **Accuracy**  | Overall correctness of predictions                 | 97.68%    |
| **Precision** | When model predicts spam, how often is it correct? | 93.66%    |
| **Recall**    | Out of all actual spam, how many did we catch?     | 88.67%    |
| **F1-Score**  | Balanced measure of precision and recall           | 91.10%    |

<br>

###### **CONFUSION MATRIX**

```
                Predicted
              Ham    Spam
Actual  Ham   965      7     ← Only 7 ham emails misclassified
       Spam    17    126     ← Caught 126 out of 143 spam emails
```


**Key Insights:**

• **965 True Negatives** — Correctly identified legitimate emails

• **126 True Positives** — Correctly identified spam emails

• **7 False Positives** — Legitimate emails marked as spam (very low!)

• **17 False Negatives** — Spam emails that slipped through

<br>

###### **REAL-WORLD APPLICATION**

The trained model was tested on unseen email messages to demonstrate real-world applicability. Predictions were compared with actual labels, and performance was visualized using a confusion matrix and ROC curve.

<br>

###### **MODEL PERSISTENCE**

The trained Multinomial Naive Bayes model and Bag of Words vectorizer were saved using `pickle`, allowing the model to be reused without retraining.

**Saved files:**

```
models/
├── spam_mnb_model.pkl
├── bow_vectorizer.pkl
```

<br>

###### **HOW TO RUN THE PROJECT**

**Clone the Repository**

```bash
git clone https://github.com/<your-username>/Spam-Email-Detection-Naive-Bayes.git
cd Spam-Email-Detection-Naive-Bayes
```

**Create Virtual Environment**

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

**Install Dependencies**

```bash
pip install -r requirements.txt
```

**Train the Model**

```bash
python src/train_model.py
```

**Predict Spam in Real Time**

```bash
python src/predict.py
```

Enter an email message when prompted to classify it as Spam or Ham.

<br>

###### **PROJECT STRUCTURE**

```
Spam-Email-Detection-Naive-Bayes/
│
├── data/
│   └── email_data.xlsx
│
├── models/
│   ├── spam_mnb_model.pkl
│   └── bow_vectorizer.pkl
│
├── src/
│   ├── preprocessing.py
│   ├── feature_extraction.py
│   ├── train_model.py
│   └── predict.py
│
├── notebooks/
│   └── Spam_Email_Detection_using_Naive_Bayes.ipynb
│
├── requirements.txt
├── README.md
└── .gitignore
```

<br>

###### **KEY LEARNINGS**

• Text preprocessing is critical for NLP-based machine learning models.

• Multinomial Naive Bayes is highly effective for text classification tasks.

• Proper model evaluation and comparison help in selecting the best model.

• Saving and reloading models enables real-world deployment.
