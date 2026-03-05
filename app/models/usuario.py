from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class UsuarioBD(Base):
    __tablename__ = "usuarios"

    id_usuario = Column(Integer, primary_key=True, index=True)

    nome = Column(String, nullable=False)
    rf = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    senha = Column(String, nullable=False)

    cargo = Column(String, nullable=False)

    ultimo_login = Column(DateTime, default=datetime.utcnow)

    #Relações
    equipamentos = relationship("EquipamentoBD", back_populates="ultimo_usuario")
    movimentacoes = relationship("MovimentacaoBD",back_populates="usuario_registro")