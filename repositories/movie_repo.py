from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models import Movie


class MovieRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all_movies(self) -> list[Movie]:
        stmt = select(Movie).where(Movie.is_deleted.is_(False)).order_by(Movie.id)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def get_movie_by_id(self, movie_id: int) -> Movie | None:
        stmt = select(Movie).where(Movie.id == movie_id)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def create_movie(
        self,
        title: str,
        director: str,
        release_year: int | None,
        duration_minutes: int,
    ) -> Movie:
        movie = Movie(
            title=title,
            director=director,
            release_year=release_year,
            duration_minutes=duration_minutes,
            is_deleted=False,
        )
        self.db.add(movie)
        await self.db.commit()
        await self.db.refresh(movie)
        return movie

    async def update_movie(self, movie_id: int, data: dict) -> Movie | None:
        movie = await self.get_movie_by_id(movie_id)
        if not movie:
            return None
        for key, value in data.items():
            setattr(movie, key, value)
        await self.db.commit()
        await self.db.refresh(movie)
        return movie

    async def delete_movie(self, movie_id: int) -> Movie | None:
        movie = await self.get_movie_by_id(movie_id)
        if not movie:
            return None
        movie.is_deleted = True
        await self.db.commit()
        await self.db.refresh(movie)
        return movie
