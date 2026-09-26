from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy.exc import OperationalError

SQLALCHEMY_DATABASE_URL = "postgresql://glitcher:glitcher@localhost/tapa"
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

try:
    # Open a connection and execute a minimal live query
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    print("CONNECTED TO DATABASE")
except OperationalError as e:
    print(f"NOT CONNECTED TO DATABASE. Error: {e}")
