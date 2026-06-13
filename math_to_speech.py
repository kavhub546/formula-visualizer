import re

def math_to_speech(expression):

    text = expression

    # Powers
    text = text.replace("^2", " squared ")
    text = text.replace("^3", " cubed ")

    # Operators
    text = text.replace("+", " plus ")
    text = text.replace("-", " minus ")
    text = text.replace("=", " equals ")
    text = text.replace("/", " divided by ")

    # Insert multiplication between number and variable
    text = re.sub(r'(\d)([a-zA-Z])', r'\1 times \2', text)

    # Insert multiplication between variables
    text = re.sub(r'([a-zA-Z])([a-zA-Z])', r'\1 times \2', text)

    # Parentheses
    text = text.replace("(", " open parenthesis ")
    text = text.replace(")", " close parenthesis ")

    # Clean spaces
    text = " ".join(text.split())

    return text


if __name__ == "__main__":

    tests = [
        "(a+b)^2",
        "a^2+2ab+b^2",
        "x^2+5x+6=0",
        "(a-b)(a+b)",
        "3x^2+4x-5"
    ]

    for t in tests:
        print()
        print("Formula :", t)
        print("Speech  :", math_to_speech(t))