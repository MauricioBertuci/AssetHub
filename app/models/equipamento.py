from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class EquipamentoBD(Base):
    __tablename__ = "equipamentos"

    id_equipamento = Column(Integer, primary_key=True, index=True)

    patrimonio = Column(String, unique=True, nullable=False)
    serial = Column(String, unique=True, nullable=True)
    modelo = Column(String, nullable=True)
    marca = Column(String, nullable=True)
    categoria = Column(String, nullable=True)

    status = Column(String, nullable=True)
    observacao = Column(String, nullable=True)

    # Foreign Keys (aparecem no banco)
    local_id = Column(Integer, ForeignKey("locais.id_local"))
    ultimo_usuario_id = Column(Integer, ForeignKey("usuarios.id_usuario"))

    # Relações ORM
    local = relationship("LocalBD", back_populates="equipamentos")
    ultimo_usuario = relationship("UsuarioBD", back_populates="equipamentos")
    movimentacoes = relationship("MovimentacaoBD",back_populates="equipamento")