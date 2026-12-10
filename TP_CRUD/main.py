import os
import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

# Imports après initialisation de Django
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from cars.router import router
from cars.exceptions import CarNotFoundError
from pathlib import Path
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse


app = FastAPI(
    title="Car Manager API",
    description="API REST de gestion de voitures",
    version="1.0.0"
)


@app.exception_handler(CarNotFoundError)
async def car_not_found_handler(
    request: Request,
    exc: CarNotFoundError
):
    return JSONResponse(
        status_code=404,
        content={"detail": str(exc)}
    )


app.include_router(router)

BASE_DIR = Path(__file__).resolve().parent

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "frontend"),
    name="static"
)


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(BASE_DIR / "frontend" / "index.html")