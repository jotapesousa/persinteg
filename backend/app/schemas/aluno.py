from typing import List, Optional
from datetime import datetime

from pydantic import BaseModel

from app.models.aluno import (
    ObjetivoTreinoEnum,
    NivelAptidaoEnum,
    FrequenciaAlcoolEnum,
)


# =====================================================================
# MapaDor
# =====================================================================


class MapaDorCreate(BaseModel):
    local_dor: str
    intensidade: int
    observacao: Optional[str] = None


class MapaDorRead(BaseModel):
    id: int
    local_dor: str
    intensidade: int
    observacao: Optional[str] = None

    model_config = {"from_attributes": True}


# =====================================================================
# Anamnese
# =====================================================================


class AnamneseCreate(BaseModel):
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

    # Dores aninhadas
    dores: List[MapaDorCreate] = []


class AnamneseRead(BaseModel):
    id: int
    pratica_atividade: bool
    tempo_atividade_ou_parado: str
    nivel_aptidao: NivelAptidaoEnum
    tempo_sono_horas: str
    sono_razoavel: bool
    profissao: str
    trabalha_em_pe_ou_sentado: str
    tempo_posicao_trabalho: str
    tem_nutricionista: bool
    habitos_saudaveis: bool
    come_frutas_verduras: bool
    bebe_agua_regularmente: bool
    fumante: bool
    historico_fumo: Optional[str] = None
    frequencia_alcool: FrequenciaAlcoolEnum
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
    dores: List[MapaDorRead] = []

    model_config = {"from_attributes": True}


# =====================================================================
# Aluno
# =====================================================================


class AlunoCreate(BaseModel):
    nome: str
    como_gosta_de_ser_chamada: Optional[str] = None
    objetivo_treino: ObjetivoTreinoEnum
    peso_kg: Optional[float] = None
    altura_m: Optional[float] = None
    anamnese: Optional[AnamneseCreate] = None


class AlunoRead(BaseModel):
    id: int
    personal_id: int
    nome: str
    como_gosta_de_ser_chamada: Optional[str] = None
    objetivo_treino: ObjetivoTreinoEnum
    peso_kg: Optional[float] = None
    altura_m: Optional[float] = None
    data_cadastro: datetime
    anamnese: Optional[AnamneseRead] = None

    model_config = {"from_attributes": True}


class AlunoUpdate(BaseModel):
    nome: Optional[str] = None
    como_gosta_de_ser_chamada: Optional[str] = None
    objetivo_treino: Optional[ObjetivoTreinoEnum] = None
    peso_kg: Optional[float] = None
    altura_m: Optional[float] = None
