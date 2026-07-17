import json
import re

from core.groq_client import generate
from core.normalizer import normalize_knowledge
from core.prompts import SYSTEM_PROMPT


def clean_json(text: str) -> str:
    """
    Removes markdown wrappers if any model returns them.
    """

    text = text.strip()

    text = re.sub(r"^```json", "", text)
    text = re.sub(r"^```", "", text)
    text = re.sub(r"```$", "", text)

    return text.strip()


def generate_knowledge(formula: str, formula_type: str) -> dict:
    """
    Generate structured educational knowledge using Groq.
    """

    prompt = f"""
{SYSTEM_PROMPT}

Formula:
{formula}

Formula Type:
{formula_type}
"""

    try:

        response = generate(prompt)
        print("\n================ RAW GROQ RESPONSE ================\n")
        print(response)
        print("\n===================================================\n")

        raw = clean_json(response)

        data = json.loads(raw)

        data = normalize_knowledge(data)

        return data

    except json.JSONDecodeError:

        raise Exception(
            "The AI model returned an invalid JSON response."
        )

    except Exception as e:

        raise Exception(
            f"Failed to generate knowledge.\n\n{e}"
        )