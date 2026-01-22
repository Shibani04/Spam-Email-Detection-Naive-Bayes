import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from preprocessing import preprocess_text
from feature_extraction import get_bow_features

df = pd.read_excel("data/email_data.xlsx")


df = df[['Label', 'Message']]

df['Label'] = df['Label'].map({'ham': 0, 'spam': 1})

df['Message'] = df['Message'].astype(str)
df = df[df['Message'].str.strip() != ""]

df['Message'] = df['Message'].apply(preprocess_text)

X = df['Message']
y = df['Label']

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    stratify=y,
    random_state=42
)

X_train_bow, X_test_bow, bow_vectorizer = get_bow_features(X_train, X_test)

model = MultinomialNB()
model.fit(X_train_bow, y_train)

with open("models/spam_mnb_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("models/bow_vectorizer.pkl", "wb") as f:
    pickle.dump(bow_vectorizer, f)

print("Model training completed successfully.")

