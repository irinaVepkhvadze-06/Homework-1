from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from schemas import MovieCreateSchema, MovieResponseSchema, MovieUpdateSchema
from Services.movies import MovieService

router = APIRouter(prefix="/movies", tags=["Movies"])


@router.get("/", response_model=list[MovieResponseSchema])
async def get_movies(db: AsyncSession = Depends(get_db)):
    return await MovieService(db).get_all_movies()


@router.get("/{movie_id}", response_model=MovieResponseSchema)
async def get_movie(movie_id: int, db: AsyncSession = Depends(get_db)):
    return await MovieService(db).get_movie_by_id(movie_id)


@router.post("/", response_model=MovieResponseSchema, status_code=status.HTTP_201_CREATED)
async def create_movie(payload: MovieCreateSchema, db: AsyncSession = Depends(get_db)):
    return await MovieService(db).create_movie(payload)


@router.patch("/{movie_id}", response_model=MovieResponseSchema)
async def update_movie(
    movie_id: int,
    payload: MovieUpdateSchema,
    db: AsyncSession = Depends(get_db),
):
    return await MovieService(db).update_movie(movie_id, payload)


@router.delete("/{movie_id}", response_model=MovieResponseSchema)
async def delete_movie(movie_id: int, db: AsyncSession = Depends(get_db)):
    return await MovieService(db).delete_movie(movie_id)
