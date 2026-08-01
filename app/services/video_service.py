from pathlib import Path

from moviepy import (
    VideoFileClip,
    AudioFileClip,
)
from moviepy.audio.fx.AudioLoop import AudioLoop


def add_background_music(
    input_video: Path,
    background_music: Path,
    output_video: Path,
):

    video = VideoFileClip(str(input_video))

    music = AudioFileClip(str(background_music))

    music = music.with_effects(
        [AudioLoop(duration=video.duration)]
    )

    final_video = video.with_audio(music)

    final_video.write_videofile(
        str(output_video),
        codec="libx264",
        audio_codec="aac"
    )

    video.close()
    music.close()
    final_video.close()