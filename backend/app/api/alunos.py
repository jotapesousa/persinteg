from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from app.core.database import get_session
from app.core.deps import get_current_personal_id
from app.models.aluno import Aluno, Anamnese, MapaDor
from app.schemas.aluno import AlunoCreate, AlunoRead, AlunoUpdate

router = APIRouter(prefix="/api/alunos", tags=["Alunos"])


# =====================================================================
# POST — Criar aluno (com anamnese + dores aninhadas)
# =====================================================================


@router.post("/", response_model=AlunoRead, status_code=status.HTTP_201_CREATED)
def criar_aluno(
    payload: AlunoCreate,
    session: Session = Depends(get_session),
    personal_id: int = Depends(get_current_personal_id),
) -> Aluno:
    """Cria um novo aluno com anamnese e mapa de dor opcionais."""

    aluno = Aluno(
        personal_id=personal_id,
        nome=payload.nome,
        como_gosta_de_ser_chamada=payload.como_gosta_de_ser_chamada,
        objetivo_treino=payload.objetivo_treino,
        peso_kg=payload.peso_kg,
        altura_m=payload.altura_m,
    )
    session.add(aluno)
    session.flush()  # garante aluno.id antes de inserir anamnese

    if payload.anamnese:
        anamnese_data = payload.anamnese.model_dump(exclude={"dores"})
        anamnese = Anamnese(aluno_id=aluno.id, **anamnese_data)
        session.add(anamnese)
        session.flush()  # garante anamnese.id antes de inserir dores

        for dor_data in payload.anamnese.dores:
            dor = MapaDor(anamnese_id=anamnese.id, **dor_data.model_dump())
            session.add(dor)

    session.commit()
    session.refresh(aluno)
    return aluno


# =====================================================================
# GET — Listar alunos do personal
# =====================================================================


@router.get("/", response_model=List[AlunoRead])
def listar_alunos(
    session: Session = Depends(get_session),
    personal_id: int = Depends(get_current_personal_id),
) -> List[Aluno]:
    """Lista todos os alunos do personal trainer logado."""

    statement = select(Aluno).where(Aluno.personal_id == personal_id)
    alunos = session.exec(statement).all()
    return alunos


# =====================================================================
# GET — Detalhe de um aluno
# =====================================================================


@router.get("/{aluno_id}", response_model=AlunoRead)
def obter_aluno(
    aluno_id: int,
    session: Session = Depends(get_session),
    personal_id: int = Depends(get_current_personal_id),
) -> Aluno:
    """Retorna os dados de um aluno específico (com anamnese e dores)."""

    statement = select(Aluno).where(
        Aluno.id == aluno_id,
        Aluno.personal_id == personal_id,
    )
    aluno = session.exec(statement).first()

    if not aluno:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Aluno não encontrado.",
        )

    return aluno


# =====================================================================
# PATCH — Atualizar dados do aluno
# =====================================================================


@router.patch("/{aluno_id}", response_model=AlunoRead)
def atualizar_aluno(
    aluno_id: int,
    payload: AlunoUpdate,
    session: Session = Depends(get_session),
    personal_id: int = Depends(get_current_personal_id),
) -> Aluno:
    """Atualiza parcialmente os dados de um aluno."""

    statement = select(Aluno).where(
        Aluno.id == aluno_id,
        Aluno.personal_id == personal_id,
    )
    aluno = session.exec(statement).first()

    if not aluno:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Aluno não encontrado.",
        )

    update_data = payload.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(aluno, key, value)

    session.add(aluno)
    session.commit()
    session.refresh(aluno)
    return aluno


# =====================================================================
# DELETE — Remover aluno (cascade)
# =====================================================================


@router.delete("/{aluno_id}", status_code=status.HTTP_200_OK)
def deletar_aluno(
    aluno_id: int,
    session: Session = Depends(get_session),
    personal_id: int = Depends(get_current_personal_id),
) -> dict[str, str]:
    """Remove um aluno e seus dados relacionados (anamnese + dores)."""

    statement = select(Aluno).where(
        Aluno.id == aluno_id,
        Aluno.personal_id == personal_id,
    )
    aluno = session.exec(statement).first()

    if not aluno:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Aluno não encontrado.",
        )

    # Cascade manual: remover dores → anamnese → aluno
    if aluno.anamnese:
        for dor in aluno.anamnese.dores:
            session.delete(dor)
        session.delete(aluno.anamnese)

    session.delete(aluno)
    session.commit()

    return {"detail": "Aluno removido com sucesso."}
