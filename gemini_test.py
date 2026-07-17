from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

formula = "x^2 + 5x + 6 = 0"
formula_type = "Quadratic"

prompt = f"""
Formula: {formula}

Type: {formula_type}

Generate:
1. Formula name
2. Beginner explanation
3. Variables involved
4. Topics you should know
5. Real-world example

Format clearly.
"""

response = client.models.generate_content(
    model="gemini-2.0-flash.5-flash",
    contents=prompt
)

print(response.text)