from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from repositories import MovieRepository
from schemas import MovieCreateSchema, MovieUpdateSchema


class MovieService:
    def __init__(self, db: AsyncSession):
        self.repository = MovieRepository(db)

    async def get_all_movies(self):
        return await self.repository.get_all_movies()

    async def get_movie_by_id(self, movie_id: int):
        movie = await self.repository.get_movie_by_id(movie_id)
        if not movie or movie.is_deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Movie not found",
            )
        return movie

    async def create_movie(self, payload: MovieCreateSchema):
        return await self.repository.create_movie(
            payload.title,
            payload.director,
            payload.release_year,
            payload.duration_minutes,
        )

    async def update_movie(self, movie_id: int, payload: MovieUpdateSchema):
        movie = await self.get_movie_by_id(movie_id)
        data = payload.model_dump(exclude_unset=True)
        return await self.repository.update_movie(movie_id, data)

    async def delete_movie(self, movie_id: int):
        movie = await self.get_movie_by_id(movie_id)
        return await self.repository.delete_movie(movie_id)