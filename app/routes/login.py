from fastapi import FastAPI, Request, Form, Depends
from fastapi.responses import RedirectResponse, HTMLResponse
from sqlalchemy.orm import Session
from fastapi.templating import Jinja2Templates
from starlette.requests import Request as StarletteRequest

from app.controller.login import login_controller
from app.models.usuario import UsuarioBD
from ..auth import criar_access_token

router = FastAPI()
templates = Jinja2Templates(directory="app/views/templates")

#Login
@router.get("/login", response_class=HTMLResponse)
def login_get(request: StarletteRequest):
    return templates.TemplateResponse("login.html", {"request": request})


@router.post("/login")
def login_post(
        request: StarletteRequest, 
        identifier: str = Form(...), 
        password: str = Form(...)):
    return login_controller(request, identifier, password)



    