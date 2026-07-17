import joblib
from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

# Load ML model
model = joblib.load("models/classifier.pkl")
vectorizer = joblib.load("models/vectorizer.pkl")

# Gemini
client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

formula = input("Enter formula: ")

# Classify
x = vectorizer.transform([formula])
formula_type = model.predict(x)[0]

print("Formula Type:", formula_type)

# Explain
prompt = f"""
Formula: {formula}
Formula Type: {formula_type}

Generate:

1. Formula Name
2. Explanation
3. Variables
4. Topics You Should Know
5. Real World Example

Return clean formatted text.
"""

response = client.models.generate_content(
    model="gemini-2.0-flash.5-flash",
    contents=prompt
)

print("\n")
print(response.text)