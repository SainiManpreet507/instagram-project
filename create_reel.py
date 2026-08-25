import os
from moviepy.editor import TextClip, CompositeVideoClip, ColorClip

def create_quote_reel(quote, author, output_filename="reel.mp4", duration=5):
    # Dimensions for 1080x1920 (Instagram Reel / Story standard)
    width, height = 1080, 1920

    # Dark Slate background
    background = ColorClip(size=(width, height), color=[15, 23, 42], duration=duration)

    # Main quote text clip
    quote_clip = TextClip(
        f'"{quote}"',
        fontsize=48,
        color='white',
        font='Arial',
        method='caption',
        size=(800, None),
        align='center'
    ).set_duration(duration).set_position('center')

    # Author text clip
    author_clip = TextClip(
        f"- {author}",
        fontsize=36,
        color='#94a3b8',
        font='Arial',
        method='caption',
        size=(800, None),
        align='center'
    ).set_duration(duration).set_position(('center', 1200))

    # Combine background and text into one video
    video = CompositeVideoClip([background, quote_clip, author_clip])
    video.write_videofile(output_filename, fps=30, codec="libx264")
    print(f"Successfully generated reel: {output_filename}")

create_quote_reel("Action is the foundational key to all success.", "SkyChat Insights")

