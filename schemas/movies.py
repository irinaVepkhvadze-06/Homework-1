from pydantic import BaseModel, ConfigDict, Field


class MovieBaseSchema(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    director: str = Field(..., min_length=1, max_length=200)
    release_year: int | None = None
    duration_minutes: int = Field(..., gt=0)


class MovieCreateSchema(MovieBaseSchema):
    pass


class MovieUpdateSchema(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    director: str | None = Field(default=None, min_length=1, max_length=200)
    release_year: int | None = None
    duration_minutes: int | None = Field(default=None, gt=0)


class MovieResponseSchema(MovieBaseSchema):
    model_config = ConfigDict(from_attributes=True)

    id: int
    is_deleted: bool