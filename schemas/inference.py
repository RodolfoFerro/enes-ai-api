"""Schemas for ML inference."""

from pydantic import BaseModel


class ImageInput(BaseModel):
    image_url: str
    user_id: str
