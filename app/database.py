from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

# Fetch variables
USER = os.getenv("user")
PASSWORD = os.getenv("password")
HOST = os.getenv("host")
PORT = os.getenv("port")
DBNAME = os.getenv("dbname")

# URL de conexão para o banco de dados
DATABASE_URL =  (
    f"postgresql+psycopg2://{USER}:{PASSWORD}@{HOST}:{PORT}/{DBNAME}"  
)

#Criar o engine
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
)

#Criar sessão
SessionLocal = sessionmaker(bind=engine)

# Base para os models
Base = declarative_base() 

# Dependencias para injetar sess]ao (FastApi)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Test the connection
try:
    with engine.connect() as connection:
        print("Connection successful!")
except Exception as e:
    print(f"Failed to connect: {e}")