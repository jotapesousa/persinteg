import enum
from datetime import datetime
from typing import List, Optional

from sqlmodel import Field, Relationship, SQLModel


# --- ENUMS ---


class ObjetivoTreinoEnum(str, enum.Enum):
    HIPERTROFIA = "Hipertrofia"
    EMAGRECIMENTO = "Emagrecimento"
    RECUPERACAO = "Recuperação"
    CONDICIONAMENTO = "Condicionamento Físico"
    OUTROS = "Outros"


class NivelAptidaoEnum(str, enum.Enum):
    ATIVO_TREINADO = "Ativo Treinado"
    ATIVO_DESTREINADO = "Ativo Destreinado"
    SEDENTARIO_ATIVO = "Sedentário Ativo"
    SEDENTARIO_INATIVO = "Sedentário Inativo"


class FrequenciaAlcoolEnum(str, enum.Enum):
    DIARIAMENTE = "Diariamente"
    OCASIONALMENTE = "Ocasionalmente"
    RARAMENTE = "Raramente"
    NAO_BEBE = "Não bebe"


# --- MODELOS ---


class MapaDor(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    anamnese_id: int = Field(foreign_key="anamnese.id")
    local_dor: str
    intensidade: int
    observacao: Optional[str] = None

    anamnese: Optional["Anamnese"] = Relationship(back_populates="dores")


class Anamnese(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    aluno_id: int = Field(foreign_key="aluno.id", unique=True)

    # Atividade física
    pratica_atividade: bool
    tempo_atividade_ou_parado: str
    nivel_aptidao: NivelAptidaoEnum

    # Sono
    tempo_sono_horas: str
    sono_razoavel: bool

    # Trabalho
    profissao: str
    trabalha_em_pe_ou_sentado: str
    tempo_posicao_trabalho: str

    # Alimentação
    tem_nutricionista: bool
    habitos_saudaveis: bool
    come_frutas_verduras: bool
    bebe_agua_regularmente: bool

    # Hábitos
    fumante: bool
    historico_fumo: Optional[str] = None
    frequencia_alcool: FrequenciaAlcoolEnum

    # Saúde
    tireoide: bool
    detalhes_tireoide: Optional[str] = None
    insonia: bool
    alteracao_pressao: bool
    detalhes_pressao: Optional[str] = None
    anemia: bool
    alteracao_taxas: bool
    detalhes_taxas: Optional[str] = None
    ansiedade: bool
    depressao: bool
    acompanhamento_mental: bool
    saude_respiratoria: Optional[str] = None
    medicamentos_continuos: Optional[str] = None
    cirurgias: Optional[str] = None
    historico_familiar: Optional[str] = None
    observacoes_gerais: Optional[str] = None

    # Relacionamentos
    aluno: Optional["Aluno"] = Relationship(back_populates="anamnese")
    dores: List[MapaDor] = Relationship(back_populates="anamnese")


class Aluno(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    personal_id: int = Field(index=True)
    nome: str
    como_gosta_de_ser_chamada: Optional[str] = None
    objetivo_treino: ObjetivoTreinoEnum
    peso_kg: Optional[float] = None
    altura_m: Optional[float] = None
    data_cadastro: datetime = Field(default_factory=datetime.utcnow)

    # Relacionamento
    anamnese: Optional[Anamnese] = Relationship(back_populates="aluno")
