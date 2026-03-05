from datetime import datetime, timedelta
import os
from typing import Optional, Dict, Any
from jose import JWTError, jwt
from passlib.context import CryptContext
import jwt


SECRET_KEY: str = os.getenv("SECRETY_KEY")
ALGORITHM: str = os.getenv("ALGORITHM")
ACESS_TOKEN_MINUTES: int = int(os.getenv("ACCESS_TOKEN_MINUTES"))

# CryptContext: prioriza bcrypt_sha256 (evita limite 72 bytes), mantém bcrypt para compatibilidade.
pwd_context = CryptContext(schemes=["bcrypt_sha256", "bcrypt"], default="bcrypt_sha256", deprecated="auto")

#Cria hash
def gerar_hach_senha(senha: str) -> str:
    return pwd_context.hash(senha)

#Verifica senha
def verificar_senha(senha: str, senha_hash: str) -> bool:
    return pwd_context.verify(senha, senha_hash)

#Verifica se precisa atualizar o hash (ex: se o algoritmo mudou)
def needs_rehash(senha_hash: str) -> bool:
    return pwd_context.needs_update(senha_hash)

# Atualiza o hash da senha se necessário
def rehash_senha(senha: str, senha_hash: str) -> Optional[str]:
    if needs_rehash(senha_hash):
        return gerar_hach_senha(senha)
    return None

# Cria token JWT com dados e expiração
def criar_access_token(dados: Dict[Any, Any]) -> str:
    dados_atualizados = dados.copy()
    expira = datetime.utcnow() + timedelta(minutes=ACESS_TOKEN_MINUTES)
    dados_atualizados["exp"] = expira
    return jwt.encode(dados_atualizados, SECRET_KEY, algorithm=ALGORITHM)

#Verifica e decodifica token JWT, retornando dados ou None se inválido
def verificar_token(token: str):
    if not token:
        return None
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except (JWTError, TypeError):
        return None
