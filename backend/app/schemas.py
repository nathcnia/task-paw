from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class ItemIn(BaseModel):
    judul: str = Field(min_length=3, max_length=120)
    kategori: str = Field(min_length=1, max_length=50)
    daerahAsal: str = Field(min_length=1, max_length=80)
    waktuMasak: int = Field(gt=0)
    tingkatKesulitan: Literal["mudah", "sedang", "sulit"]


class ItemOut(ItemIn):
    model_config = ConfigDict(from_attributes=True)
    id: str
