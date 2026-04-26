import os
from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile

from core.settings import settings


class StorageService:
    def __init__(self):
        self.upload_dir = Path(settings.BUCKET_MEDIA)
        self._ensure_directory_exists()

    def _ensure_directory_exists(self) -> None:
        self.upload_dir.mkdir(parents=True, exist_ok=True)

    def _get_extension(self, filename: str) -> str:
        return os.path.splitext(filename)[1].lower()

    def _generate_filename(self, original_filename: str) -> str:
        extension = self._get_extension(original_filename)
        return f'{uuid4()}{extension}'

    async def save(self, file: UploadFile, dir: str) -> str:
        if file.content_type not in settings.AVATAR_ALLOWED_TYPES:
            raise ValueError(f'File type {file.content_type} not allowed')

        file_size = 0
        content = await file.read()
        file_size = len(content)

        AVATAR_MAX_SIZE_BYTES: int = settings.MAX_SIZE_MB * 1024 * 1024

        if file_size > AVATAR_MAX_SIZE_BYTES:
            raise ValueError(f'File size exceeds {AVATAR_MAX_SIZE_BYTES}MB limit')

        await file.seek(0)

        filename = self._generate_filename(file.filename or 'avatar.jpg')
        file_dir = self.upload_dir / dir
        file_dir.mkdir(parents=True, exist_ok=True)

        file_path = file_dir / filename
        with open(file_path, 'wb') as buffer:
            buffer.write(content)

        return f'/{file_path}'

    def delete(self, avatar_url: str) -> bool:
        if not avatar_url:
            return False

        relative_path = avatar_url.lstrip('/')
        file_path = Path(relative_path)

        if file_path.exists():
            file_path.unlink()
            return True
        return False


storage_service = StorageService()
