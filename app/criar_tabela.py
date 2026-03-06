from db import engine, Base
# from models import *  # garante que os models registraram no Base
from models.equipamento import EquipamentoBD
from models.local import LocalBD
from models.movimentacao import MovimentacaoBD
from models.usuario import UsuarioBD 

Base.metadata.create_all(bind=engine)
print("OK")