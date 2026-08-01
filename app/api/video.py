from fastapi import APIRouter, UploadFile, File
from fastapi.responses import FileResponse
from pathlib import Path

from app.config import (
    UPLOAD_FOLDER,
    OUTPUT_FOLDER,
    MUSIC_FOLDER,
)

from app.utils.file_utils import save_upload_file
from app.services.video_service import add_background_music

router = APIRouter()


@router.post("/add-background-music")
async def add_music(
    video: UploadFile = File(...)
):
    input_path = UPLOAD_FOLDER / video.filename

    save_upload_file(video, input_path)

    music_path = MUSIC_FOLDER / "background.mp3"

    output_path = OUTPUT_FOLDER / f"music_{video.filename}"

    add_background_music(
        input_video=input_path,
        background_music=music_path,
        output_video=output_path,
    )

    return FileResponse(
        path=output_path,
        media_type="video/mp4",
        filename=output_path.name,
    )