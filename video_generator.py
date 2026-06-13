import os
from moviepy import ImageClip, AudioFileClip, concatenate_videoclips

clips = []

for i in range(1, 6):

    image_path = f"slides/scene_{i}.png"
    audio_path = f"generated/audio/scene_{i}.mp3"

    audio = AudioFileClip(audio_path)

    clip = (
        ImageClip(image_path)
        .with_duration(audio.duration)
        .with_audio(audio)
    )

    clips.append(clip)

final_video = concatenate_videoclips(
    clips,
    method="compose"
)

os.makedirs("generated/videos", exist_ok=True)

output_path = "generated/videos/final_video.mp4"

final_video.write_videofile(
    output_path,
    fps=24
)

print(f"Video saved: {output_path}")