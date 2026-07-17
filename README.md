<div align="center">

# 🧠 Formula Visualizer

### *AI-Powered Mathematical Learning & Visualization System*

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Groq](https://img.shields.io/badge/Groq_AI-F55036?style=for-the-badge&logo=groq&logoColor=white)](https://groq.com/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-22c55e?style=for-the-badge)]()

<br/>

> **Transform any mathematical formula into a fully narrated educational video — with AI-generated explanations, interactive knowledge graphs, and animated step-by-step breakdowns.**

</div>

---

## 📖 Overview

**Formula Visualizer** is an end-to-end AI-powered educational platform that takes a raw mathematical formula as input and produces a complete learning experience — including formula classification, structured knowledge extraction, an interactive cognitive knowledge graph, an AI-generated video storyboard, narrated audio, and a rendered educational video.

Designed for students, educators, and self-learners, the system bridges the gap between abstract mathematical notation and deep conceptual understanding.

---

## 🎯 Problem Statement

Mathematics education often fails students because formulas are presented without context, prerequisite structure, or visual intuition. Learners are expected to memorize equations without understanding *what they mean*, *where they come from*, or *how they connect to the real world*.

Formula Visualizer solves this by:

- **Automatically classifying** any formula by type (Linear, Quadratic, Polynomial, Identity, etc.)
- **Generating AI knowledge** — name, domain, variables, explanation, and a real-world example
- **Building a cognitive knowledge graph** showing prerequisite concepts and learning pathways
- **Producing an educational video** with scene-by-scene narration, formula transformations, and audio

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 🔍 **Formula Classification** | ML model classifies formulas into types using TF-IDF + Random Forest |
| 🤖 **AI Knowledge Extraction** | Groq LLaMA generates structured JSON knowledge for any formula |
| 🧠 **Cognitive Knowledge Graph** | Interactive directed graph showing prerequisite learning paths |
| 📽️ **AI Storyboard Generator** | Automatically creates scene-by-scene video scripts |
| 🎤 **Text-to-Speech Narration** | Each scene gets auto-generated audio via gTTS |
| 🎬 **Educational Video Rendering** | Slide frames + audio combined into a final MP4 video |
| 🖼️ **Formula Image Rendering** | LaTeX-quality formula images rendered per scene using Matplotlib |
| 📚 **Structured Learning Path** | 8–10 step prerequisite learning pathway for every formula |

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    FORMULA VISUALIZER                        │
│                    Streamlit UI (app_v2.py)                  │
└───────────────────┬─────────────────────────────────────────┘
                    │
         ┌──────────▼──────────┐
         │   Formula Input      │
         │  (Text / Image)      │
         └──────────┬──────────┘
                    │
         ┌──────────▼──────────┐
         │  ML Classifier       │
         │  TF-IDF Vectorizer   │
         │  Random Forest       │ ──► Formula Type
         └──────────┬──────────┘
                    │
         ┌──────────▼──────────┐
         │   Knowledge Engine   │
         │  (KnowledgeEngine)   │
         └──┬─────────┬────────┘
            │         │
   ┌────────▼──┐  ┌───▼──────────────┐
   │ AI Engine │  │  Video Script    │
   │ Groq LLaMA│  │  Generator       │
   └────────┬──┘  └───┬──────────────┘
            │          │
   ┌────────▼──┐  ┌───▼──────────────┐
   │ Cognitive │  │ Renderer Selector│
   │ Graph     │  │ (Algebra / etc.) │
   │ (NetworkX)│  └───┬──────────────┘
   └────────┬──┘      │
            │    ┌────▼──────────────┐
            │    │ Audio Generator   │
            │    │ (gTTS per scene)  │
            │    └────┬──────────────┘
            │         │
            │    ┌────▼──────────────┐
            │    │  Video Generator  │
            │    │  (MoviePy)        │
            │    └───────────────────┘
            │
   ┌────────▼──────────┐
   │ Pyvis HTML Graph  │
   │ (Interactive)     │
   └───────────────────┘
```

---

## 🔄 Workflow

```mermaid
flowchart TD
    A(["🖊️ User Enters Formula"]) --> B["ML Classifier\nTF-IDF + Random Forest"]
    B --> C{"Formula Type\nDetected"}
    C --> D["KnowledgeEngine\nGroq LLaMA 3.3-70B"]
    D --> E["📘 Structured Knowledge\nName · Domain · Variables · Explanation"]
    D --> F["🧠 Cognitive Graph\nNetworkX + Pyvis"]
    D --> G["🎬 Video Storyboard\n5–8 Scenes with Animations"]
    G --> H["🖼️ Slide Renderer\nPillow + Matplotlib LaTeX"]
    G --> I["🎤 Audio Narration\ngTTS per Scene"]
    H --> J["🎬 Video Compiler\nMoviePy MP4"]
    I --> J
    F --> K(["Interactive HTML Graph"])
    J --> L(["📺 Educational Video"])
    E --> M(["📚 Learning Path Display"])
```

---

## 🛠️ Technology Stack

| Category | Technology | Purpose |
|---|---|---|
| **Frontend / UI** | Streamlit | Web application interface |
| **ML — Classification** | scikit-learn (Random Forest) | Formula type classification |
| **ML — Feature Extraction** | TF-IDF Vectorizer (char n-grams) | Formula text → numeric features |
| **AI — Knowledge Generation** | Groq API (LLaMA 3.3-70B) | Structured educational knowledge |
| **Graph Engine** | NetworkX + Pyvis | Cognitive knowledge graph building |
| **Formula Rendering** | Matplotlib + Pillow | LaTeX-quality formula slide images |
| **Text-to-Speech** | gTTS (Google TTS) | Scene narration audio |
| **Video Assembly** | MoviePy | Combine slides + audio into MP4 |
| **Environment Config** | python-dotenv | Secure API key management |
| **Data Processing** | Pandas, NumPy | Dataset handling and manipulation |
| **Math Parsing** | SymPy | Symbolic formula evaluation |
| **Image Processing** | OpenCV, Pillow | Image loading and manipulation |

---

## 📁 Project Structure

```
formula-visualizer/
│
├── 📄 app.py                     # Original Streamlit app (v1)
├── 📄 app_v2.py                  # Main Streamlit app (v2 — use this)
│
├── 📂 core/                      # Core engine modules
│   ├── ai_engine.py              # Groq AI knowledge generation
│   ├── graph_engine.py           # Cognitive graph builder (NetworkX)
│   ├── graph_visualizer.py       # Pyvis HTML graph renderer
│   ├── groq_client.py            # Groq API client with key rotation
│   ├── knowledge_engine.py       # Orchestrates AI + graph + video script
│   ├── models.py                 # Pydantic data models
│   ├── normalizer.py             # Formula text normalization
│   ├── ocr.py                    # Image-to-formula OCR (Gemini Vision)
│   ├── prompts.py                # System prompts for AI generation
│   └── video_script.py           # Video storyboard generation
│
├── 📂 renderers/                  # Scene slide renderers
│   ├── algebra_renderer.py        # Algebra formula scene renderer
│   ├── formula_renderer.py        # LaTeX formula image renderer
│   ├── factorization_renderer.py  # Factorization scene renderer
│   ├── linear_renderer.py         # Linear formula renderer
│   ├── quadratic_renderer.py      # Quadratic formula renderer
│   └── polynomial_renderer.py     # Polynomial formula renderer
│
├── 📂 models/                     # Trained ML model artifacts
│   ├── classifier.pkl             # Random Forest classifier
│   └── vectorizer.pkl             # TF-IDF vectorizer
│
├── 📂 data/                       # Training datasets
│   └── algebra_dataset.csv        # Generated formula training data
│
├── 📂 generated/                  # Runtime outputs
│   ├── audio/                     # Per-scene MP3 narration files
│   ├── videos/                    # Final MP4 educational videos
│   ├── formulas/                  # Rendered formula images
│   └── video_script.json          # AI-generated storyboard JSON
│
├── 📂 slides/                     # Rendered scene slide PNGs
│
├── 📄 train.py                    # ML model training script
├── 📄 generate_dataset.py         # Synthetic formula dataset generator
├── 📄 renderer_selector.py        # Picks correct renderer by formula type
├── 📄 audio_generator.py          # Converts storyboard narration to audio
├── 📄 video_generator.py          # Assembles slides + audio into video
├── 📄 requirements.txt            # Python dependencies
└── 📄 .env                        # API keys (not committed to Git)
```

---

## ⚙️ Installation Guide

### Prerequisites

- Python 3.10 or higher
- A [Groq API Key](https://console.groq.com/) (free tier available)
- `ffmpeg` installed and available on your system PATH (required by MoviePy)

### Step 1 — Clone the Repository

```bash
git clone https://github.com/kavhub546/formula-visualizer.git
cd formula-visualizer
```

### Step 2 — Create a Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

> **Note:** You may also need `gtts`, `moviepy`, and `pyvis` if not already in requirements:
> ```bash
> pip install gtts moviepy pyvis networkx
> ```

### Step 4 — Configure Environment Variables

Create a `.env` file in the project root:

```env
# Primary Groq API Key
GROQ_API_KEY_1=your_groq_api_key_here

# Optional: Additional keys for rotation (avoids rate limits)
GROQ_API_KEY_2=your_second_groq_api_key_here

# Optional: Gemini API Key (for image-to-formula OCR)
GEMINI_API_KEY=your_gemini_api_key_here
```

> 💡 **Tip:** The system automatically rotates across multiple Groq API keys if one hits a rate limit.

### Step 5 — Train the ML Classifier

```bash
# Generate the training dataset (already exists in /data)
python generate_dataset.py

# Train and save the classifier
python train.py
```

### Step 6 — Run the Application

```bash
streamlit run app_v2.py
```

The app will open at `http://localhost:8501`

---

## 🚀 Usage Instructions

1. **Open the app** at `http://localhost:8501`
2. **Enter a mathematical formula** in the text input field

   Examples:
   ```
   (a+b)^2
   x^2 + 5x + 6 = 0
   sin^2(x) + cos^2(x) = 1
   F = ma
   ```

3. **View AI Knowledge** — the system detects formula type and generates:
   - Formula name and domain
   - Variable definitions
   - Full explanation
   - Real-world example

4. **Explore the Learning Path** — expandable steps from prerequisites to the formula

5. **Interact with the Cognitive Graph** — a live, draggable HTML knowledge graph showing concept relationships

6. **Review the AI Storyboard** — scene-by-scene animation plans with formula states, highlights, and narration

7. **Generate the Educational Video** — click the button to render slides, generate audio, and compile the final MP4

---

## 📊 Dataset Information

| Property | Details |
|---|---|
| **Dataset File** | `data/algebra_dataset.csv` |
| **Total Samples** | ~26,000+ synthetic formula samples |
| **Formula Types** | Linear, Quadratic, Polynomial, Identity, Function |
| **Generation Method** | Programmatic generation via `generate_dataset.py` |
| **Features** | Raw formula string |
| **Labels** | Formula type (multi-class classification) |

### Dataset Breakdown

| Formula Type | Description | Example |
|---|---|---|
| **Linear** | `y = mx + b` form | `y=3x+5` |
| **Quadratic** | Standard quadratic form | `2x^2+3x-1=0` |
| **Polynomial** | Degree 3+ expressions | `3x^3+2x^2+x` |
| **Identity** | Algebraic identities | `(a+b)^2` |
| **Function** | Explicit function notation | `f(x)=2x+5` |

---

## 🤖 Machine Learning / AI Components

### 1. Formula Classifier

| Property | Details |
|---|---|
| **Algorithm** | Random Forest Classifier |
| **Feature Extraction** | TF-IDF Vectorizer (character-level n-grams, range 1–4) |
| **Train/Test Split** | 80% / 20% |
| **Estimators** | 100 decision trees |
| **Saved Artifacts** | `models/classifier.pkl`, `models/vectorizer.pkl` |

Character-level TF-IDF is specifically chosen for mathematical formulas — it captures symbolic patterns like `x^2`, `sin(`, and `+b` that are invisible to word-level tokenizers.

### 2. Groq LLaMA Knowledge Engine

The `KnowledgeEngine` queries Groq's LLaMA API to generate a rich, structured JSON document for each formula:

```json
{
  "formula_name": "Square of a Binomial",
  "domain": "Algebra",
  "explanation": "...",
  "variables": [{"name": "a", "meaning": "First term"}, ...],
  "learning_path": [{"step": 1, "concept": "Variables", "description": "..."}],
  "storyboard": [{"scene": 1, "animation": "write_formula", "narration": "..."}],
  "real_world_example": "..."
}
```

---

## 🔌 API Integration

| API | Provider | Usage |
|---|---|---|
| **Groq Chat Completions** | [Groq](https://console.groq.com/) | LLaMA 3.3-70B for knowledge generation |
| **Gemini Vision** | [Google AI](https://ai.google.dev/) | Image-to-formula OCR extraction (optional) |
| **Google TTS (gTTS)** | Google | Scene narration audio generation |

### Groq Model Fallback Strategy

The `groq_client.py` implements an automatic model + key rotation strategy:

```
Primary Model:   llama-3.3-70b-versatile
Fallback Model:  llama-3.1-8b-instant
Key Rotation:    GROQ_API_KEY_1 → GROQ_API_KEY_2 → ...
```

If a key or model fails (e.g., rate limit), the system automatically retries the next model and then the next key.

---

## 🎬 Results and Outputs

After processing a formula, the system produces:

| Output | Location | Description |
|---|---|---|
| **Knowledge JSON** | `generated/video_script.json` | Full AI-generated storyboard |
| **Cognitive Graph** | Displayed in-app | Interactive HTML knowledge graph |
| **Scene Slides** | `slides/scene_*.png` | 1280×720 rendered slide images |
| **Audio Narration** | `generated/audio/scene_*.mp3` | Per-scene TTS narration |
| **Final Video** | `generated/videos/final_video.mp4` | Complete educational MP4 |

---

## 🔮 Future Enhancements

- [ ] 🧮 **LaTeX Input Support** — Accept standard LaTeX math notation
- [ ] 📷 **Image Upload** — Photograph a formula on paper and extract it via Gemini Vision OCR
- [ ] 🌐 **Multi-Language Narration** — Generate audio in multiple languages using gTTS locale support
- [ ] 📈 **Interactive Graph Plotting** — Live Matplotlib/Plotly graphs for formula visualization
- [ ] 🗂️ **Formula History** — Save and revisit previously explored formulas
- [ ] 🎨 **Custom Video Themes** — Dark, light, and custom color themes for generated slides
- [ ] 🧪 **Quiz Generator** — Auto-generate practice questions from the learning path
- [ ] ☁️ **Cloud Deployment** — One-click deploy to Streamlit Cloud or Hugging Face Spaces
- [ ] 📖 **Export to PDF** — Export knowledge cards and learning paths as downloadable PDFs
- [ ] 🔁 **Fine-tuned Classifier** — Expand to cover Calculus, Trigonometry, and Physics formulas

---

## 👥 Contributors

<table>
  <tr>
    <td align="center">
      <strong>Puniket</strong><br/>
      <sub>Lead Developer · AI Integration · ML Pipeline</sub><br/>
      <a href="https://github.com/kavhub546">@kavhub546</a>
    </td>
  </tr>
</table>

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

```
MIT License

Copyright (c) 2026 Puniket

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```

---

## 🙏 Acknowledgements

- [Groq](https://groq.com/) for blazing-fast LLaMA inference
- [Streamlit](https://streamlit.io/) for the rapid UI framework
- [NetworkX](https://networkx.org/) & [Pyvis](https://pyvis.readthedocs.io/) for graph engine and visualization
- [MoviePy](https://zulko.github.io/moviepy/) for video assembly
- [scikit-learn](https://scikit-learn.org/) for the ML classification pipeline

---

<div align="center">

Made with ❤️ and 🧠 by **Puniket**

⭐ *If you find this project useful, please consider giving it a star!* ⭐

</div>
