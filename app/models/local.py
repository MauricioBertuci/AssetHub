from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database import Base


class LocalBD(Base):
    __tablename__ = "locais"

    id_local = Column(Integer, primary_key=True, index=True)

    predio = Column(String, nullable=False)
    andar = Column(String, nullable=False)
    sala = Column(String, nullable=True)
    setor = Column(String, nullable=True)

    descricao = Column(String, nullable=True)

    # Relações
    equipamentos = relationship("EquipamentoBD", back_populates="local")
    movimentacoes_origem = relationship("MovimentacaoBD",foreign_keys="MovimentacaoBD.local_origem_id")
    movimentacoes_destino = relationship("MovimentacaoBD",foreign_keys="MovimentacaoBD.local_novo_id")