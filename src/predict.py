import pickle
from preprocessing import preprocess_text

with open("models/spam_mnb_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("models/bow_vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

def predict_email(email_text):
    cleaned = preprocess_text(email_text)
    features = vectorizer.transform([cleaned])
    prediction = model.predict(features)[0]
    return "SPAM" if prediction == 1 else "HAM"

if __name__ == "__main__":
    text = input("Enter email text: ")
    print(predict_email(text))
