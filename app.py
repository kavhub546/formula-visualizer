import streamlit as st
import joblib
from google import genai
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
from sympy import sympify
from sympy.abc import x
import re
import os
from dotenv import load_dotenv
load_dotenv()
# -------------------
# LOAD MODELS
# -------------------

model = joblib.load("models/classifier.pkl")
vectorizer = joblib.load("models/vectorizer.pkl")

# -------------------
# GEMINI
# -------------------

client = genai.Client(
    api_key=os.getenv("GROQ_API_KEY")
)

# -------------------
# UI
# -------------------

st.title("From Formula to Visualization")

formula_text = st.text_input("Enter Algebraic Formula")

uploaded_file = st.file_uploader(
    "Upload Formula Image",
    type=["png", "jpg", "jpeg"]
)

formula = None

# -------------------
# TEXT INPUT
# -------------------

if formula_text:
    formula = formula_text

# -------------------
# IMAGE INPUT
# -------------------

elif uploaded_file:

    image = Image.open(uploaded_file)

    response = client.models.generate_content(
        model="gemini-2.0-flash.5-flash",
        contents=[
            "Extract the algebraic formula from this image. Return only the formula.",
            image
        ]
    )

    formula = response.text.strip()

    st.subheader("Extracted Formula")
    st.code(formula)

# -------------------
# CLASSIFY + EXPLAIN
# -------------------

if formula:

    x_input = vectorizer.transform([formula])

    formula_type = model.predict(x_input)[0]

    st.subheader("Formula Type")
    st.write(f"Formula Type: '{formula_type}'")

    prompt = f"""
Formula: {formula}

Formula Type: {formula_type}

Generate:

1. Formula Name
2. Explanation
3. Variables
4. Topics You Should Know
5. Real World Example

Return formatted text.
"""
    st.write("DEBUG FORMULA:", formula)
    st.write("DEBUG TYPE:", formula_type)

    explanation = client.models.generate_content(
        model="llama-3.3-70b-versatile",
        contents=prompt
    )

    if st.button("Generate Educational Video"):

        import subprocess
        

        with st.spinner("Generating video..."):
            with open("current_formula.txt", "w") as f:
                f.write(formula)

            with open("current_formula_type.txt", "w") as f:
                f.write(formula_type)
                
            subprocess.run(["python", "renderer_selector.py"])
            subprocess.run(["python", "audio_generator.py"])
            subprocess.run(["python", "video_generator.py"])

    st.success("Video Generated!")

    video_path = "generated/videos/final_video.mp4"

    if os.path.exists(video_path):

        st.video(video_path)

    else:

        st.error("Video file not found.")
        
    st.subheader("Explanation")
    st.write(explanation.text)

    # -------------------
    # GRAPH VISUALIZATION
    # -------------------

    st.subheader("Visualization")

    if formula_type == "Linear":

        x = np.linspace(-10, 10, 500)
        y = 2 * x + 3

        fig, ax = plt.subplots()
        ax.plot(x, y)
        ax.grid(True)

        st.pyplot(fig)

    elif formula_type == "Quadratic":

        formula_for_graph = formula.replace("^", "**")

        if "=" in formula_for_graph:
            formula_for_graph = formula_for_graph.split("=")[0]

        formula_for_graph = re.sub(
            r'(\d)x',
            r'\1*x',
            formula_for_graph
        )

        expr = sympify(formula_for_graph)

        x_vals = np.linspace(-10, 10, 500)

        y_vals = []

        for val in x_vals:
            y_vals.append(float(expr.subs(x, val)))

        fig, ax = plt.subplots()

        ax.plot(x_vals, y_vals)

        ax.grid(True)

        st.pyplot(fig)
    
    elif formula_type == "Polynomial":

        x = np.linspace(-10, 10, 500)
        y = x**3 + 2*x**2 + x

        fig, ax = plt.subplots()
        ax.plot(x, y)
        ax.grid(True)

        st.pyplot(fig)

    else:
        st.info(
            "Graph visualization currently supported for Linear, Quadratic and Polynomial formulas."
        )