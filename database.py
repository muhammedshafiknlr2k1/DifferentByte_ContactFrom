from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = 'postgresql://postgres:root@localhost:5432/DifferentByteContact'

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=True)

def get_db():
    db = SessionLocal()
    try:
        yield db
    except:
        db.close()


Base = declarative_base()

