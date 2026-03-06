from fastapi import FastAPI, Depends
from fastapi.staticfiles import StaticFiles


# --- Rotas ---
from app.routes.login import router as login_router

app = FastAPI(title="AssetHub")
app.mount("/static", StaticFiles(directory="app/views/static"), name="static")


# --- Rotas Públicas ---
app.include_router(login_router, tags=["Autenticação"])