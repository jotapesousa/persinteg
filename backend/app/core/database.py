from collections.abc import Generator

from sqlmodel import Session, SQLModel, create_engine

from app.core.config import settings
import app.models  # noqa: F401 — registra as tabelas no metadata

engine = create_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,
)


def init_db() -> None:
    """Cria todas as tabelas definidas nos modelos SQLModel."""
    SQLModel.metadata.create_all(engine)


def get_session() -> Generator[Session, None, None]:
    """Generator para injeção de dependência de sessão do banco."""
    with Session(engine) as session:
        yield session
