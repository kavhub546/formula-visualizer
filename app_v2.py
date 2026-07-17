import os
import json
import subprocess

import joblib
import streamlit as st
from dotenv import load_dotenv

from core.knowledge_engine import KnowledgeEngine
from core.graph_visualizer import GraphVisualizer

load_dotenv()

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Formula to Visualization",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 Formula to Visualization")
st.caption("AI Powered Mathematical Learning System")

# --------------------------------------------------
# LOAD ML MODELS
# --------------------------------------------------

model = joblib.load("models/classifier.pkl")
vectorizer = joblib.load("models/vectorizer.pkl")

# --------------------------------------------------
# INPUT
# --------------------------------------------------

st.header("📥 Input")

formula_text = st.text_input(
    "Enter Mathematical Formula"
)



formula = None

# --------------------------------------------------
# TEXT INPUT
# --------------------------------------------------

if formula_text:

    formula = formula_text.strip()

# --------------------------------------------------
# KNOWLEDGE EXTRACTION
# --------------------------------------------------

if formula:

    x_input = vectorizer.transform([formula])

    formula_type = model.predict(x_input)[0]

    st.success(f"Detected Formula Type : {formula_type}")

    try:

        with st.spinner("Generating AI Knowledge..."):

            engine = KnowledgeEngine(
                formula,
                formula_type
            )

        knowledge = engine.get_knowledge()

        graph = engine.get_graph()

        visualizer = GraphVisualizer(graph)

        graph_file = visualizer.visualize()

        video_script = engine.get_video_script()

        os.makedirs("generated", exist_ok=True)

        with open(
            "generated/video_script.json",
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                video_script,
                f,
                indent=4,
                ensure_ascii=False
            )

    except Exception as e:

        st.error(str(e))
        st.stop()

    # --------------------------------------------------
    # AI KNOWLEDGE
    # --------------------------------------------------

    st.header("📘 AI Knowledge")

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Formula Name")
        st.info(knowledge["formula_name"])

        st.subheader("Domain")
        st.info(knowledge["domain"])

        st.subheader("Variables")

        if knowledge["variables"]:

            for variable in knowledge["variables"]:
                st.write(f"• {variable}")

        else:

            st.write("No variables detected.")

    with col2:

        st.subheader("Real World Example")
        st.write(knowledge["real_world_example"])

    st.subheader("Explanation")
    st.write(knowledge["explanation"])

    # --------------------------------------------------
    # LEARNING PATH
    # --------------------------------------------------

    st.header("📚 Learning Path")

    for step in knowledge["learning_path"]:

        with st.expander(
            f"Step {step['step']} : {step['concept']}"
        ):

            st.write(step["description"])

    # --------------------------------------------------
    # COGNITIVE GRAPH
    # --------------------------------------------------

    st.header("🧠 Cognitive Graph")

    with open(
        graph_file,
        "r",
        encoding="utf-8"
    ) as f:

        html = f.read()

    st.components.v1.html(
        html,
        height=760,
        scrolling=True
    )

    # --------------------------------------------------
    # VIDEO SCRIPT
    # --------------------------------------------------

    st.header("🎬 AI Storyboard")

    for scene in video_script:

        with st.expander(
            f"Scene {scene.get('scene', '')} : {scene.get('title', '')}"
        ):

            st.markdown("### 📐 Formula State")
            st.code(scene.get("formula_state", "Not Generated"))

            st.markdown("### 🎥 Animation")
            st.success(scene.get("animation", "Not Generated"))

            st.markdown("### ✨ Highlight")

            highlight = scene.get("highlight", [])

            if highlight:
                st.write(highlight)
            else:
                st.write("None")

            st.markdown("### 👁 Visual Description")
            st.info(scene.get("visual_description", "Not Generated"))

            st.markdown("### 🗣 Narration")
            st.write(scene.get("narration", ""))

            st.divider()

    # --------------------------------------------------
    # GENERATE VIDEO
    # --------------------------------------------------

    st.header("🎥 Educational Video")

    if st.button(
        "Generate Educational Video",
        key="generate_video_button"
    ):

        with st.spinner("Rendering video..."):

            subprocess.run(
                ["python", "renderer_selector.py"],
                check=True
            )

            subprocess.run(
                ["python", "audio_generator.py"],
                check=True
            )

            subprocess.run(
                ["python", "video_generator.py"],
                check=True
            )

        video_path = "generated/videos/final_video.mp4"

        if os.path.exists(video_path):

            st.success("Educational Video Generated Successfully!")

            st.video(video_path)

        else:

            st.error("Video generation failed.")