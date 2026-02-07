"""Schemas for shopping cart."""

from pydantic import BaseModel


class CartItem(BaseModel):
    item: str
