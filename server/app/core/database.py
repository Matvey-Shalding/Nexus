from app.core.config import Environment, settings
from sqlalchemy import MetaData
from sqlalchemy.ext.asyncio import AsyncEngine, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

# database engine

engine: AsyncEngine = create_async_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    echo=settings.SQLALCHEMY_ECHO
    if settings.ENVIRONMENT != Environment.PRODUCTION
    else False,
)


# one connection to a conversation

SessionLocal = async_sessionmaker(
    bind=engine, autoflush=False, autocommit=False, expire_on_commit=False
)

# a util function which is used to create a db session and automatically close it


async def get_db():

    db = SessionLocal()

    try:
        # return a connection

        yield db

    except Exception:
        await db.rollback()
        raise

    finally:
        # close a connection

        await db.close()


# base class for all sqlalcehmy models


class Base(DeclarativeBase):
    metadata = MetaData(
        naming_convention={
            "ix": "ix_%(column_0_label)s",
            "uq": "uq_%(table_name)s_%(column_0_name)s",
            "ck": "ck_%(table_name)s_%(constraint_name)s",
            "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
            "pk": "pk_%(table_name)s",
        }
    )
