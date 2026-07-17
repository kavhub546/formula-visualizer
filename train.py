import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load dataset
df = pd.read_csv("data/master_formula_data.csv")

# Features and labels
X = df["formula"]
y = df["label"]

# Convert formulas into numerical features
vectorizer = TfidfVectorizer(
    analyzer="char",
    ngram_range=(1, 4)
)

X_vec = vectorizer.fit_transform(X)

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X_vec,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Evaluate
predictions = model.predict(X_test)

accuracy = accuracy_score(
    y_test,
    predictions
)

print("Accuracy:", accuracy)

# Save model
joblib.dump(
    model,
    "models/classifier.pkl"
)

joblib.dump(
    vectorizer,
    "models/vectorizer.pkl"
)

print("Model saved successfully.")