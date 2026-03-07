from pydantic import BaseModel, Field
from fastapi import Form


#Shared Base Schema=====================================
class ArtBase(BaseModel):
    artname: str = Field(...,min_length=2, max_length=100)
    artist: str = Field(...,min_length=2, max_length=100)
    price: int = Field(..., ge=0)
    image: str | None = Field(default=None, max_length=255)


#Schema for Create (POST request)===========================
class ArtCreate(ArtBase):
    pass


class ArtCreateForm:
    def __init__(
        self,
        artname: str = Form(..., min_length=2, max_length=100),
        artist: str = Form(..., min_length=2, max_length=100),
        price: int = Form(..., ge=0),
    ):
        self.artname = artname
        self.artist = artist
        self.price = price

    def to_art_create(self, image_url: str | None = None) -> ArtCreate:
        return ArtCreate(
            artname=self.artname,
            artist=self.artist,
            price=self.price,
            image=image_url
        )


#Schema for Update (PUT/PATCH)=======================================
class ArtUpdate(BaseModel):
    artname: str | None = Field(default=None,min_length=2, max_length=100)
    artist: str | None = Field(default=None,min_length=2, max_length=100)
    price: int | None = Field(default=None, ge=0)
    image: str | None = Field(default=None, max_length=255)


#Schema for Response================================================
class ArtResponse(ArtBase):
    id: int

    model_config = {
        "from_attributes": True  # VERY IMPORTANT for SQLAlchemy
    }