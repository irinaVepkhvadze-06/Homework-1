from fastapi import FastAPI

from routers import movies_router

app = FastAPI(title="Movie Catalog")

app.include_router(movies_router)