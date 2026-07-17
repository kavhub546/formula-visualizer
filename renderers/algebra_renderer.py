from PIL import Image, ImageDraw, ImageFont
import os
import textwrap

from renderers.formula_renderer import render_formula

BACKGROUND = (20, 24, 35)
WHITE = (245, 245, 245)
BLUE = (88, 166, 255)
GRAY = (180, 180, 180)
YELLOW = (255, 215, 0)


def load_font(size):
    try:
        return ImageFont.truetype("arial.ttf", size)
    except:
        return ImageFont.load_default()


TITLE_FONT = load_font(48)
TEXT_FONT = load_font(34)
SMALL_FONT = load_font(26)


# --------------------------------------------------
# Helper Function
# --------------------------------------------------

def paste_formula(img, formula_text, y_position):

    os.makedirs("generated/formulas", exist_ok=True)

    temp_path = "generated/formulas/temp_formula.png"

    render_formula(
        formula_text,
        temp_path
    )

    formula = Image.open(temp_path).convert("RGBA")

    # Resize if necessary

    MAX_WIDTH = 1050
    MAX_HEIGHT = 140

    w, h = formula.size

    scale = min(
        MAX_WIDTH / w,
        MAX_HEIGHT / h,
        1.0
    )

    formula = formula.resize(
        (
            int(w * scale),
            int(h * scale)
        ),
        Image.LANCZOS
    )

    x = (1280 - formula.width) // 2

    img.paste(
        formula,
        (x, y_position),
        formula
    )


# --------------------------------------------------
# Render Scene
# --------------------------------------------------

def render_scene(scene, previous_formula=None):

    os.makedirs("slides", exist_ok=True)

    img = Image.new(
        "RGB",
        (1280, 720),
        BACKGROUND
    )

    draw = ImageDraw.Draw(img)

    # --------------------------------------------------
    # Title
    # --------------------------------------------------

    draw.text(
        (50, 30),
        scene.get("title", ""),
        fill=WHITE,
        font=TITLE_FONT
    )

    draw.line(
        [(40, 95), (1240, 95)],
        fill=(60, 60, 60),
        width=2
    )

    # --------------------------------------------------
    # Formula Transformation
    # --------------------------------------------------

    draw.text(
        (50, 115),
        "Formula Transformation",
        fill=BLUE,
        font=TEXT_FONT
    )

    current_formula = scene.get(
        "formula_state",
        ""
    )

    if previous_formula:

        draw.text(
            (610, 170),
            "↓",
            fill=YELLOW,
            font=TITLE_FONT
        )

        paste_formula(
            img,
            previous_formula,
            150
        )

        paste_formula(
            img,
            current_formula,
            260
        )

    else:

        paste_formula(
            img,
            current_formula,
            190
        )

    draw.line(
        [(40, 420), (1240, 420)],
        fill=(60, 60, 60),
        width=2
    )

    # --------------------------------------------------
    # Narration
    # --------------------------------------------------

    draw.text(
        (50, 445),
        "Narration",
        fill=BLUE,
        font=TEXT_FONT
    )

    narration = textwrap.fill(
        scene.get(
            "narration",
            ""
        ),
        width=82
    )

    draw.text(
        (70, 495),
        narration,
        fill=GRAY,
        font=SMALL_FONT
    )

    # --------------------------------------------------
    # Scene Number
    # --------------------------------------------------

    draw.text(
        (1080, 660),
        f"Scene {scene.get('scene', '')}",
        fill=BLUE,
        font=TEXT_FONT
    )

    img.save(
        f"slides/scene_{scene.get('scene', 1)}.png"
    )


# --------------------------------------------------
# Render Video
# --------------------------------------------------

def render_video(video_script):

    os.makedirs(
        "slides",
        exist_ok=True
    )

    previous_formula = None

    for scene in video_script:

        render_scene(
            scene,
            previous_formula
        )

        previous_formula = scene.get(
            "formula_state",
            None
        )

    print("Slides Generated Successfully.")