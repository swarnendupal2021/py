from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    # What is DeclarativeBase?    #
    # It is the foundation for SQLAlchemy ORM models.    #
    # Every database model we create will inherit from Base.    #
    # SQLAlchemy uses this base class to maintain metadata about our database tables.
    pass