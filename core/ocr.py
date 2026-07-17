from pix2text import Pix2Text

p2t = Pix2Text()

def extract_formula(image_path):

    result = p2t.recognize(image_path)

    return repr(result)

import re

def normalize_formula(formula: str):

    formula = formula.strip()

    # Remove $$...$$
    formula = formula.replace("$$", "")

    # Remove \( \)
    formula = formula.replace("\\(", "")
    formula = formula.replace("\\)", "")

    # x^{2} -> x^2
    formula = re.sub(
        r"\^\{([^}]*)\}",
        r"^\1",
        formula
    )

    # Remove spaces
    formula = formula.replace(" ", "")

    return formula