from ..models.usuario import UsuarioBD
from fastapi import Request
from datetime import timedelta
from app.auth import verificar_senha, criar_access_token
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from sqlalchemy import or_

async def login_controller(request: Request, db: Session):
    form = await request.form()

    # um campo só no form: "identifier" (email ou RF)
    identifier = (form.get("identifier") or "").strip()
    senha = form.get("senha") or ""

    if not identifier or not senha:
        return RedirectResponse("/login?error=Informe%20email/RF%20e%20senha", status_code=303)

    # normaliza email se o usuário digitou com espaços/maiúsculas
    identifier_norm = identifier.lower()

    usuario = (
        db.query(UsuarioBD)
        .filter(
            or_(
                UsuarioBD.email == identifier_norm,
                UsuarioBD.rf == identifier 
            )
        )
        .first()
    )

    if not usuario or not verificar_senha(senha, usuario.senha):
        return RedirectResponse("/login?error=Credenciais%20inválidas", status_code=303)

    access_token = criar_access_token(
        data={"sub": usuario.id_usuario}, 
        expires_delta=timedelta(minutes=30)
    )

    response = RedirectResponse("/dashboard", status_code=303)
    response.set_cookie(
        key="access_token",
        value=f"Bearer {access_token}",
        httponly=True, 
        # secure=True,        # em HTTPS
    )
    return response