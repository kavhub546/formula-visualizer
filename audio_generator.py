from gtts import gTTS
import os

os.makedirs("generated/audio", exist_ok=True)

with open("current_formula.txt", "r") as f:
    formula = f.read().strip()
    spoken_formula = formula

    spoken_formula = spoken_formula.replace("(a+b)^2",
    "open parenthesis a plus b close parenthesis squared")

    spoken_formula = spoken_formula.replace("(a-b)^2",
    "open parenthesis a minus b close parenthesis squared")

    spoken_formula = spoken_formula.replace("a^2-b^2",
    "a squared minus b squared")

    spoken_formula = spoken_formula.replace("^2",
    " squared")

    spoken_formula = spoken_formula.replace("^3",
    " cubed")

    spoken_formula = spoken_formula.replace("+",
    " plus ")

spoken_formula = spoken_formula.replace("-",
    " minus ")

spoken_formula = spoken_formula.replace("=",
    " equals ")
audio_texts = [
    f"This is the algebraic formula {spoken_formula}",
    f"We are analyzing the expression {spoken_formula}",
    f"This formula contains algebraic variables and operators",
    f"We can study and transform the expression algebraically",
    f"This concludes the analysis of {spoken_formula}"
]

for i, text in enumerate(audio_texts, start=1):

    tts = gTTS(text)

    tts.save(
        f"generated/audio/scene_{i}.mp3"
    )

print("Audio generated.")