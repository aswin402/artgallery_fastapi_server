import os
import uuid
import anyio
from fastapi import UploadFile, HTTPException

UPLOAD_DIR = "uploads"

ALLOWED_TYPES = [
    "image/jpeg",
    "image/png",
    "image/webp",
    "image/jpg",
]

MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB


def sanitize_filename(name: str):
    return (
        name.lower()
        .replace(" ", "-")
    )


async def save_image(file: UploadFile):

    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=400,
            detail="Only JPG, PNG, WEBP images allowed"
        )

    contents = await file.read()

    if len(contents) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail="Image must be smaller than 5MB"
        )

    os.makedirs(UPLOAD_DIR, exist_ok=True)

    name, ext = os.path.splitext(file.filename or "")

    safe_name = sanitize_filename(name)

    short_id = str(uuid.uuid4()).split("-")[0]

    filename = f"{safe_name}-{short_id}{ext}"

    path = os.path.join(UPLOAD_DIR, filename)

    async_path = anyio.Path(path)
    await async_path.write_bytes(contents)

    return f"/uploads/{filename}"
