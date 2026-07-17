import json

from renderers.algebra_renderer import render_video

with open("generated/video_script.json", "r", encoding="utf-8") as f:
    video_script = json.load(f)

render_video(video_script)

print("Slides generated.")