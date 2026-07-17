import json
import os
import re

from gtts import gTTS

# --------------------------------------------------
# OUTPUT DIRECTORY
# --------------------------------------------------

os.makedirs("generated/audio", exist_ok=True)


# --------------------------------------------------
# Convert Math Text to Natural Speech
# --------------------------------------------------

def format_math_for_speech(text):

    # Powers
    text = text.replace("^2", " squared")
    text = text.replace("^3", " cubed")

    # Multiplication
    text = text.replace("*", " times ")

    # Division
    text = text.replace("/", " divided by ")

    # Equals
    text = text.replace("=", " equals ")

    # Plus / Minus
    text = text.replace("+", " plus ")
    text = text.replace("-", " minus ")

    # Common functions
    text = text.replace("sin", "sine")
    text = text.replace("cos", "cosine")
    text = text.replace("tan", "tangent")
    text = text.replace("ln", "natural logarithm")
    text = text.replace("log", "logarithm")

    # Integrals
    text = text.replace("∫", "integral of")

    # Square root
    text = text.replace("√", "square root of ")

    # Separate variables like ab -> a b
    text = re.sub(r"\bab\b", "a b", text)
    text = re.sub(r"\bac\b", "a c", text)
    text = re.sub(r"\bbc\b", "b c", text)
    text = re.sub(r"\bcd\b", "c d", text)
    text = re.sub(r"\bxy\b", "x y", text)
    text = re.sub(r"\byz\b", "y z", text)

    # Collapse extra spaces
    text = re.sub(r"\s+", " ", text)

    return text.strip()


# --------------------------------------------------
# LOAD VIDEO SCRIPT
# --------------------------------------------------

with open(
    "generated/video_script.json",
    "r",
    encoding="utf-8"
) as f:

    video_script = json.load(f)


# --------------------------------------------------
# GENERATE AUDIO
# --------------------------------------------------

for scene in video_script:

    narration = format_math_for_speech(
        scene["narration"]
    )

    print(f"Generating Audio : Scene {scene['scene']}")
    print(narration)

    tts = gTTS(
        text=narration,
        lang="en",
        slow=False
    )

    tts.save(
        f"generated/audio/scene_{scene['scene']}.mp3"
    )

print("All narration audio generated successfully.")