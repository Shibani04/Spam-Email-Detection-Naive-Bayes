from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer

def get_bow_features(X_train, X_test, max_features=3000):
    vectorizer = CountVectorizer(max_features=max_features)
    X_train_bow = vectorizer.fit_transform(X_train)
    X_test_bow = vectorizer.transform(X_test)
    return X_train_bow, X_test_bow, vectorizer

def get_tfidf_features(X_train, X_test, max_features=3000):
    vectorizer = TfidfVectorizer(max_features=max_features)
    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_test_tfidf = vectorizer.transform(X_test)
    return X_train_tfidf, X_test_tfidf, vectorizer
