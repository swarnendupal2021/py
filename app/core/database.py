import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import sessionmaker

load_dotenv();
database_url = os.getenv("DATABASE_URL")
if not database_url:
    raise ValueError("DATABASE_URL is missing")

engine = create_engine(
    url = database_url,
    pool_pre_ping=True
)
# Create a reusable session factory
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

# FastAPI database dependency
def get_db():
    db = SessionLocal() #We would provide a Core Connection, not an ORM Session.
    try:
        yield db
        #Unlike return, yield pauses the function.It provides the value to the caller and waits until the caller has
        # finished using it. This is particularly useful for resource management.
    finally:
        db.close()
def test_database_connection():

        try:
            with engine.connect() as connection:  # Python automatically cleans up the connection when the block finishes
                result = connection.execute(text("SELECT version()"))
                print("Connected to PostgreSQL successfully!")
                print(result.scalar())  # Returns the first column of the first row

        except SQLAlchemyError as exc:
            print("Database connection failed!")
            print(f"Error: {exc}")


       # from app.core.database import test_database_connection

       # if __name__ == "__main__":
test_database_connection()