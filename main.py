from fastapi import FastAPI
from app.routes.home import router as home_router
from app.routes.summaries import router as summaries_router

app = FastAPI()

app.include_router(home_router)
app.include_router(summaries_router)
