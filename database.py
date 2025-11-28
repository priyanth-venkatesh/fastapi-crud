from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql://karthikpriyanth@localhost:5432/testdb"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

'''
SQLAlchemy Core (sqlalchemy) is for low-level components.
SQLAlchemy ORM (sqlalchemy.orm) is for high-level components.
'''