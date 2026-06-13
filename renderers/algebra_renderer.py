from PIL import Image, ImageDraw, ImageFont
import os

BACKGROUND = (20, 24, 35)
WHITE = (245, 245, 245)
BLUE = (88, 166, 255)

def render_algebra(formula):

    os.makedirs("slides", exist_ok=True)

    try:
        title_font = ImageFont.truetype("arial.ttf", 50)
        formula_font = ImageFont.truetype("arial.ttf", 80)
    except:
        title_font = ImageFont.load_default()
        formula_font = ImageFont.load_default()

    scenes = [
        ("Formula Introduction", formula),
        ("Expression Breakdown", formula),
        ("Algebraic Transformation", formula),
        ("Mathematical Interpretation", formula),
        ("Final Summary", formula)
    ]

    for i, (title, content) in enumerate(scenes, start=1):

        img = Image.new("RGB", (1280, 720), BACKGROUND)
        draw = ImageDraw.Draw(img)

        draw.text(
            (50, 40),
            title,
            fill=WHITE,
            font=title_font
        )

        draw.text(
            (150, 280),
            content,
            fill=BLUE,
            font=formula_font
        )

        img.save(f"slides/scene_{i}.png")

    print("Algebra slides generated.")