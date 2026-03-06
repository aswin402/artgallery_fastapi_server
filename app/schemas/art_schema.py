from pydantic import BaseModel, Field


#Shared Base Schema=====================================
class ArtBase(BaseModel):
    artname: str = Field(...,min_length=2, max_length=100)
    artist: str = Field(...,min_length=2, max_length=100)
    price: int = Field(..., ge=0)
    image: str = Field(..., max_length=100)


#Schema for Create (POST request)===========================
class ArtCreate(ArtBase):
    pass


#Schema for Update (PUT/PATCH)=======================================
class ArtUpdate(BaseModel):
    artname: str | None = Field(default=None,min_length=2, max_length=100)
    artist: str | None = Field(default=None,min_length=2, max_length=100)
    price: int | None = Field(default=None, ge=0)
    image: str | None = Field(default=None, max_length=100)


#Schema for Response================================================
class ArtResponse(ArtBase):
    id: int

    model_config = {
        "from_attributes": True  # VERY IMPORTANT for SQLAlchemy
    }