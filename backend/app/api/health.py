from fastapi import APIRouter, Depends
from sqlmodel import Session, text

from app.core.database import get_session

router = APIRouter(prefix="/api", tags=["Health"])


@router.get("/health")
def health_check() -> dict[str, str]:
    """Retorna status básico da API."""
    return {"status": "ok"}


@router.get("/health/db")
def health_check_db(
    session: Session = Depends(get_session),
) -> dict[str, str]:
    """Verifica conexão com o banco de dados."""
    try:
        session.exec(text("SELECT 1"))
        return {"status": "ok", "database": "connected"}
    except Exception as e:
        return {"status": "error", "database": str(e)}
