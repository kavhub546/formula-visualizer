import joblib

model = joblib.load("models/classifier.pkl")
vectorizer = joblib.load("models/vectorizer.pkl")

while True:
    formula = input("Enter formula: ")

    x = vectorizer.transform([formula])

    prediction = model.predict(x)

    print("Predicted class:", prediction[0])