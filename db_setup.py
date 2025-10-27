from sqlalchemy import create_engine, Column, Integer, String, Float, ARRAY, MetaData, Table
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://postgres:Srijagan@localhost:5432/documents_db"

engine = create_engine(DATABASE_URL)
metadata = MetaData()

documents = Table(
    "documents", metadata,
    Column("id", Integer, primary_key=True),
    Column("title", String, nullable=False),
    Column("abstract", String, nullable=False),
    Column("embedding_vector", ARRAY(Float), nullable=False)
)

metadata.create_all(engine)

SessionLocal = sessionmaker(bind=engine)
