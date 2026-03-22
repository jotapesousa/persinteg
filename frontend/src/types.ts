// --- Enums (espelham o backend) ---

export type ObjetivoTreino =
  | "Hipertrofia"
  | "Emagrecimento"
  | "Recuperação"
  | "Condicionamento Físico"
  | "Outros";

export type NivelAptidao =
  | "Ativo Treinado"
  | "Ativo Destreinado"
  | "Sedentário Ativo"
  | "Sedentário Inativo";

export type FrequenciaAlcool =
  | "Diariamente"
  | "Ocasionalmente"
  | "Raramente"
  | "Não bebe";

// --- Models ---

export interface MapaDor {
  id: number;
  local_dor: string;
  intensidade: number;
  observacao: string | null;
}

export interface Anamnese {
  id: number;
  pratica_atividade: boolean;
  tempo_atividade_ou_parado: string;
  nivel_aptidao: NivelAptidao;
  tempo_sono_horas: string;
  sono_razoavel: boolean;
  profissao: string;
  trabalha_em_pe_ou_sentado: string;
  tempo_posicao_trabalho: string;
  tem_nutricionista: boolean;
  habitos_saudaveis: boolean;
  come_frutas_verduras: boolean;
  bebe_agua_regularmente: boolean;
  fumante: boolean;
  historico_fumo: string | null;
  frequencia_alcool: FrequenciaAlcool;
  tireoide: boolean;
  detalhes_tireoide: string | null;
  insonia: boolean;
  alteracao_pressao: boolean;
  detalhes_pressao: string | null;
  anemia: boolean;
  alteracao_taxas: boolean;
  detalhes_taxas: string | null;
  ansiedade: boolean;
  depressao: boolean;
  acompanhamento_mental: boolean;
  saude_respiratoria: string | null;
  medicamentos_continuos: string | null;
  cirurgias: string | null;
  historico_familiar: string | null;
  observacoes_gerais: string | null;
  dores: MapaDor[];
}

export interface Aluno {
  id: number;
  personal_id: number;
  nome: string;
  como_gosta_de_ser_chamada: string | null;
  objetivo_treino: ObjetivoTreino;
  peso_kg: number | null;
  altura_m: number | null;
  data_cadastro: string;
  anamnese: Anamnese | null;
}
