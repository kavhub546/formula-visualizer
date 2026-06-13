from video_generator import create_video

text = """
This is a quadratic equation.
The graph forms a parabola.
The roots are the values where the graph intersects the x-axis.
"""

video_path = create_video(text)

print(video_path)