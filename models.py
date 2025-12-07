from sqlalchemy import create_engine, Column, Integer, String, Text
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class Client(Base):
    __tablename__ = "clients"
    id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False)
    email = Column(String(200), nullable=True)
    company = Column(String(200), nullable=True)
    notes = Column(Text, nullable=True)
    logo_filename = Column(String(300), nullable=True)

# SQLite file nằm cùng folder
DATABASE_URL = "sqlite:///clients.db"

engine = create_engine(DATABASE_URL, echo=False, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
