from fastapi import FastAPI

try:
    from .app.controllers.weather import router
except ImportError:
    from app.controllers.weather import router

app = FastAPI(title="City Weather API")
app.include_router(router)
