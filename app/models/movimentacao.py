from sqlalchemy import Column, String, Integer, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime


class MovimentacaoBD(Base):
    __tablename__ = "movimentacoes"

    id_movimentacao = Column(Integer, primary_key=True, index=True)

    equipamento_id = Column(Integer, ForeignKey("equipamentos.id_equipamento"), nullable=False)
    local_origem_id = Column(Integer, ForeignKey("locais.id_local"), nullable=True)
    local_novo_id = Column(Integer, ForeignKey("locais.id_local"), nullable=False)

    usuario_registro_id = Column(Integer, ForeignKey("usuarios.id_usuario"), nullable=False)

    motivo = Column(String, nullable=True)
    observacao = Column(String, nullable=True)

    data_movimentacao = Column(DateTime, default=datetime.utcnow)

    # relationships
    equipamento = relationship("EquipamentoBD", back_populates="movimentacoes")
    local_origem = relationship("LocalBD",foreign_keys=[local_origem_id])
    local_novo = relationship("LocalBD", foreign_keys=[local_novo_id])
    usuario_registro = relationship("UsuarioBD", back_populates="movimentacoes")