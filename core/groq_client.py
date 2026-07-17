import json
import os
import time

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# --------------------------------------------------
# MODELS (Best → Fastest)
# --------------------------------------------------

MODELS = [
    "llama-3.3-70b-versatile",
    "llama-3.1-8b-instant"
]

# --------------------------------------------------
# LOAD ALL API KEYS
# --------------------------------------------------

GROQ_KEYS = []

index = 1

while True:

    key = os.getenv(f"GROQ_API_KEY_{index}")

    if not key:
        break

    GROQ_KEYS.append(key)

    index += 1

if not GROQ_KEYS:
    raise Exception("No GROQ_API_KEY_* found in .env")

# --------------------------------------------------
# GENERATE
# --------------------------------------------------

def generate(prompt: str):

    last_error = None

    for key_number, api_key in enumerate(GROQ_KEYS, start=1):

        client = Groq(api_key=api_key)

        for model in MODELS:

            try:

                print(f"\nUsing Key {key_number}")
                print(f"Trying Model: {model}")

                response = client.chat.completions.create(

                    model=model,

                    temperature=0.2,

                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "You are an educational AI.\n"
                                "Return ONLY valid JSON.\n"
                                "Do not use markdown.\n"
                                "Do not use ```json."
                            )
                        },
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]

                )

                content = response.choices[0].message.content.strip()

                # Validate JSON before returning
                json.loads(content)

                print("Success!")

                return content

            except Exception as e:

                print(f"Failed -> Key {key_number} | {model}")
                print(e)

                last_error = e

                time.sleep(2)

                continue

    raise Exception(
        f"\nAll Groq API keys failed.\n\nLast Error:\n{last_error}"
    )