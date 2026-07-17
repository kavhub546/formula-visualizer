from google import genai
import os
from dotenv import load_dotenv
load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

formula = input("Enter formula: ")

prompt = f"""
Formula: {formula}

Generate a 5-scene educational storyboard.

Return ONLY valid JSON.

Example:

{{
  "scene_1": {{
      "visual": "...",
      "audio": "..."
  }},
  "scene_2": {{
      "visual": "...",
      "audio": "..."
  }},
  "scene_3": {{
      "visual": "...",
      "audio": "..."
  }},
  "scene_4": {{
      "visual": "...",
      "audio": "..."
  }},
  "scene_5": {{
      "visual": "...",
      "audio": "..."
  }}
}}
"""
import json

response = client.models.generate_content(
    model="gemini-2.0-flash.5-flash",
    contents=prompt
)

print(response.text)

with open("storyboard.json", "w", encoding="utf-8") as f:
    f.write(response.text)

print("Storyboard saved to storyboard.json")