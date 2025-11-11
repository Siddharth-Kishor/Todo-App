from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# SQLite3
SQLALCHEMY_DATABASE_URL = "sqlite:///./todosapp.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})

# PostgreSQL - win -> services -> postgresql-64-18 -> start (current settings: properties -> startup type -> mannual)
# SQLALCHEMY_DATABASE_URL = "postgresql://postgres:<password>@localhost/TodoApplicationDatabase"
# engine = create_engine(SQLALCHEMY_DATABASE_URL)

# MySQL
# SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:<password>@127.0.0.1:3306/TodoApplicationDatabase"
# engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()