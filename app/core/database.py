from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.exc import OperationalError

SQLALCHEMY_DATABASE_URL = "postgresql://glitcher:glitcher@localhost/tapa"
engine = create_engine(SQLALCHEMY_DATABASE_URL)


class Base(DeclarativeBase):
    pass

try:
    # Open a connection and execute a minimal live query
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    print("CONNECTED TO DATABASE")
except OperationalError as e:
    print(f"NOT CONNECTED TO DATABASE. Error: {e}")
