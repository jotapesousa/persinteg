<script setup lang="ts">
import { ref, onMounted, computed } from "vue";
import { useRoute, useRouter } from "vue-router";
import { getAluno } from "@/services/api";
import type { Aluno } from "@/types";

const route = useRoute();
const router = useRouter();

const aluno = ref<Aluno | null>(null);
const loading = ref(true);
const error = ref<string | null>(null);

const alunoId = computed(() => Number(route.params.id));

onMounted(async () => {
  try {
    aluno.value = await getAluno(alunoId.value);
  } catch {
    error.value = "Aluno não encontrado.";
  } finally {
    loading.value = false;
  }
});

function getInitials(nome: string): string {
  return nome
    .split(" ")
    .slice(0, 2)
    .map((w) => w[0])
    .join("")
    .toUpperCase();
}

// Labels legíveis para a anamnese (campos booleanos)
const boolFields = [
  { key: "pratica_atividade", label: "Pratica atividade física" },
  { key: "sono_razoavel", label: "Sono razoável" },
  { key: "tem_nutricionista", label: "Tem nutricionista" },
  { key: "habitos_saudaveis", label: "Hábitos saudáveis" },
  { key: "come_frutas_verduras", label: "Come frutas/verduras" },
  { key: "bebe_agua_regularmente", label: "Bebe água regularmente" },
  { key: "fumante", label: "Fumante" },
  { key: "tireoide", label: "Tireoide" },
  { key: "insonia", label: "Insônia" },
  { key: "alteracao_pressao", label: "Alteração de pressão" },
  { key: "anemia", label: "Anemia" },
  { key: "alteracao_taxas", label: "Alteração de taxas" },
  { key: "ansiedade", label: "Ansiedade" },
  { key: "depressao", label: "Depressão" },
  { key: "acompanhamento_mental", label: "Acompanhamento mental" },
] as const;

const textFields = [
  { key: "tempo_atividade_ou_parado", label: "Tempo de atividade/parado" },
  { key: "nivel_aptidao", label: "Nível de aptidão" },
  { key: "tempo_sono_horas", label: "Horas de sono" },
  { key: "profissao", label: "Profissão" },
  { key: "trabalha_em_pe_ou_sentado", label: "Trabalha em pé ou sentado" },
  { key: "tempo_posicao_trabalho", label: "Tempo na posição" },
  { key: "frequencia_alcool", label: "Frequência de álcool" },
] as const;

const optionalTextFields = [
  { key: "historico_fumo", label: "Histórico de fumo" },
  { key: "detalhes_tireoide", label: "Detalhes tireoide" },
  { key: "detalhes_pressao", label: "Detalhes pressão" },
  { key: "detalhes_taxas", label: "Detalhes taxas" },
  { key: "saude_respiratoria", label: "Saúde respiratória" },
  { key: "medicamentos_continuos", label: "Medicamentos contínuos" },
  { key: "cirurgias", label: "Cirurgias" },
  { key: "historico_familiar", label: "Histórico familiar" },
  { key: "observacoes_gerais", label: "Observações gerais" },
] as const;

function getFieldValue(obj: Record<string, unknown>, key: string): unknown {
  return obj[key];
}
</script>

<template>
  <div class="flex flex-col min-h-screen">
    <!-- Loading -->
    <div v-if="loading" class="flex items-center justify-center py-20 flex-1">
      <div class="flex flex-col items-center gap-3">
        <div class="size-10 border-4 border-primary border-t-transparent rounded-full animate-spin"></div>
        <span class="text-slate-500 font-medium">Carregando...</span>
      </div>
    </div>

    <!-- Error -->
    <div v-else-if="error" class="flex flex-col items-center justify-center py-20 flex-1 gap-4">
      <div class="bg-red-50 text-red-700 px-6 py-4 rounded-xl border border-red-200 flex items-center gap-3">
        <span class="material-symbols-outlined">error</span>
        <span class="font-medium">{{ error }}</span>
      </div>
      <button
        class="text-primary font-bold hover:underline"
        @click="router.push('/alunos')"
      >
        ← Voltar para lista
      </button>
    </div>

    <!-- Content -->
    <div v-else-if="aluno" class="max-w-5xl mx-auto w-full px-6 md:px-10 py-8 space-y-6">
      <!-- Back + Profile Header -->
      <div class="flex flex-col gap-4">
        <button
          class="flex items-center gap-2 text-slate-600 hover:text-primary transition-colors self-start py-2 px-3 -ml-3 rounded-lg hover:bg-slate-100"
          @click="router.push('/alunos')"
        >
          <span class="material-symbols-outlined">arrow_back</span>
          <span class="text-lg font-bold">Voltar</span>
        </button>

        <div
          class="flex flex-col md:flex-row gap-4 items-center bg-white p-5 rounded-xl shadow-sm border border-slate-100"
        >
          <div class="relative shrink-0">
            <div
              class="size-16 rounded-full bg-gradient-to-br from-primary to-lilac-soft flex items-center justify-center text-white text-xl font-bold shadow-sm"
            >
              {{ getInitials(aluno.nome) }}
            </div>
            <div
              class="absolute bottom-0 right-0 bg-teal-soft rounded-full p-1 border-2 border-white"
            >
              <div class="w-2 h-2 bg-white rounded-full"></div>
            </div>
          </div>
          <div class="flex-1 flex flex-col md:flex-row md:items-center justify-between gap-4 text-center md:text-left w-full">
            <div class="flex flex-col">
              <div class="flex items-center justify-center md:justify-start gap-2 mb-1">
                <h1 class="text-2xl font-bold text-slate-900 tracking-tight">{{ aluno.nome }}</h1>
                <span
                  class="inline-flex items-center px-2 py-0.5 rounded-full text-xs font-bold bg-teal-soft/10 text-teal-soft border border-teal-soft/20"
                >
                  Ativo
                </span>
              </div>
              <div class="flex flex-wrap justify-center md:justify-start gap-3 text-sm">
                <div v-if="aluno.como_gosta_de_ser_chamada" class="flex items-center gap-1.5 text-slate-600">
                  <span class="material-symbols-outlined text-primary text-base">badge</span>
                  <span class="font-medium">{{ aluno.como_gosta_de_ser_chamada }}</span>
                </div>
                <div class="flex items-center gap-1.5 text-slate-600">
                  <span class="material-symbols-outlined text-primary text-base">fitness_center</span>
                  <span class="font-medium">{{ aluno.objetivo_treino }}</span>
                </div>
                <template v-if="aluno.peso_kg || aluno.altura_m">
                  <span class="hidden md:inline text-slate-300">|</span>
                  <div class="flex items-center gap-1.5 text-slate-600">
                    <span class="material-symbols-outlined text-primary text-base">monitor_weight</span>
                    <span class="font-medium">
                      {{ aluno.peso_kg ? `${aluno.peso_kg} kg` : "" }}
                      {{ aluno.peso_kg && aluno.altura_m ? "·" : "" }}
                      {{ aluno.altura_m ? `${aluno.altura_m} m` : "" }}
                    </span>
                  </div>
                </template>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Anamnese -->
      <template v-if="aluno.anamnese">
        <section class="bg-white rounded-2xl p-6 shadow-sm border border-slate-100">
          <div class="flex items-center gap-3 mb-6">
            <div class="p-2 bg-primary/10 rounded-lg text-primary">
              <span class="material-symbols-outlined">medical_information</span>
            </div>
            <h2 class="text-xl font-bold text-slate-900">Anamnese</h2>
          </div>

          <!-- Text fields -->
          <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 mb-6">
            <div
              v-for="field in textFields"
              :key="field.key"
              class="flex flex-col p-4 bg-slate-50 rounded-xl"
            >
              <span class="text-xs text-slate-400 font-semibold uppercase tracking-wide mb-1">{{ field.label }}</span>
              <span class="text-sm font-bold text-slate-900">{{ getFieldValue(aluno.anamnese as unknown as Record<string, unknown>, field.key) }}</span>
            </div>
          </div>

          <!-- Bool fields -->
          <h3 class="text-sm font-bold text-slate-500 uppercase tracking-wider mb-3">Condições de Saúde</h3>
          <div class="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-3 mb-6">
            <div
              v-for="field in boolFields"
              :key="field.key"
              :class="[
                'flex items-center gap-2 px-3 py-2 rounded-lg text-sm font-medium',
                getFieldValue(aluno.anamnese as unknown as Record<string, unknown>, field.key)
                  ? 'bg-primary/10 text-primary'
                  : 'bg-slate-50 text-slate-400',
              ]"
            >
              <span class="material-symbols-outlined text-base">
                {{ getFieldValue(aluno.anamnese as unknown as Record<string, unknown>, field.key) ? "check_circle" : "cancel" }}
              </span>
              <span>{{ field.label }}</span>
            </div>
          </div>

          <!-- Optional text fields -->
          <div
            v-if="optionalTextFields.some((f) => getFieldValue(aluno!.anamnese as unknown as Record<string, unknown>, f.key))"
          >
            <h3 class="text-sm font-bold text-slate-500 uppercase tracking-wider mb-3">Observações</h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
              <template v-for="field in optionalTextFields" :key="field.key">
                <div
                  v-if="getFieldValue(aluno.anamnese as unknown as Record<string, unknown>, field.key)"
                  class="flex flex-col p-4 bg-slate-50 rounded-xl"
                >
                  <span class="text-xs text-slate-400 font-semibold uppercase tracking-wide mb-1">{{ field.label }}</span>
                  <span class="text-sm font-medium text-slate-700">{{ getFieldValue(aluno.anamnese as unknown as Record<string, unknown>, field.key) }}</span>
                </div>
              </template>
            </div>
          </div>
        </section>

        <!-- Mapa de Dor -->
        <section
          v-if="aluno.anamnese.dores.length > 0"
          class="bg-white rounded-2xl p-6 shadow-sm border border-slate-100"
        >
          <div class="flex items-center gap-3 mb-6">
            <div class="p-2 bg-coral-soft/10 rounded-lg text-coral-soft">
              <span class="material-symbols-outlined">body_system</span>
            </div>
            <h2 class="text-xl font-bold text-slate-900">Mapa de Dor</h2>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div
              v-for="dor in aluno.anamnese.dores"
              :key="dor.id"
              class="flex items-start gap-4 p-4 bg-slate-50 rounded-xl"
            >
              <div
                class="size-12 rounded-xl bg-coral-soft/10 flex items-center justify-center shrink-0"
              >
                <span class="text-lg font-black text-coral-soft">{{ dor.intensidade }}</span>
              </div>
              <div class="flex flex-col">
                <span class="text-base font-bold text-slate-900">{{ dor.local_dor }}</span>
                <span class="text-sm text-slate-500 mt-0.5">
                  Intensidade: {{ dor.intensidade }}/10
                </span>
                <span v-if="dor.observacao" class="text-sm text-slate-600 mt-1 italic">
                  "{{ dor.observacao }}"
                </span>
              </div>
            </div>
          </div>
        </section>
      </template>

      <!-- Sem anamnese -->
      <section
        v-else
        class="bg-white rounded-2xl p-8 shadow-sm border border-slate-100 flex flex-col items-center gap-4"
      >
        <div class="size-16 rounded-full bg-alert-yellow/10 flex items-center justify-center">
          <span class="material-symbols-outlined text-3xl text-alert-yellow">assignment_late</span>
        </div>
        <p class="text-slate-600 text-lg font-medium">Anamnese ainda não preenchida.</p>
        <button class="bg-primary text-white px-6 py-3 rounded-xl font-bold hover:bg-primary-dark transition-colors">
          Preencher Anamnese
        </button>
      </section>

      <!-- Treino Atual (mock) -->
      <section class="bg-white rounded-2xl p-6 shadow-sm border border-slate-100">
        <div class="flex items-center gap-3 mb-6 pb-4 border-b border-slate-100">
          <div class="p-3 bg-primary/10 rounded-xl text-primary">
            <span class="material-symbols-outlined text-3xl">exercise</span>
          </div>
          <h2 class="text-2xl font-bold text-slate-900">Treino Atual</h2>
        </div>
        <div class="flex flex-col items-center py-8 gap-3 text-slate-400">
          <span class="material-symbols-outlined text-5xl">fitness_center</span>
          <p class="font-medium">Nenhum treino vinculado ainda.</p>
          <p class="text-sm">(Funcionalidade das próximas iterações)</p>
        </div>
      </section>
    </div>
  </div>
</template>
