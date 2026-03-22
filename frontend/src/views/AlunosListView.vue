<script setup lang="ts">
import { ref, computed, onMounted } from "vue";
import { useRouter } from "vue-router";
import { getAlunos } from "@/services/api";
import type { Aluno } from "@/types";

const router = useRouter();
const alunos = ref<Aluno[]>([]);
const loading = ref(true);
const search = ref("");
const error = ref<string | null>(null);

onMounted(async () => {
  try {
    alunos.value = await getAlunos();
  } catch (e) {
    error.value = "Erro ao carregar alunos.";
  } finally {
    loading.value = false;
  }
});

const filteredAlunos = computed(() => {
  if (!search.value.trim()) return alunos.value;
  const q = search.value.toLowerCase();
  return alunos.value.filter(
    (a) =>
      a.nome.toLowerCase().includes(q) ||
      a.como_gosta_de_ser_chamada?.toLowerCase().includes(q)
  );
});

function getInitials(nome: string): string {
  return nome
    .split(" ")
    .slice(0, 2)
    .map((w) => w[0])
    .join("")
    .toUpperCase();
}

function getObjetivoColor(objetivo: string): string {
  const map: Record<string, string> = {
    Hipertrofia: "bg-primary/10 text-primary",
    Emagrecimento: "bg-coral-soft/10 text-rose-700",
    "Recuperação": "bg-alert-yellow/10 text-yellow-700",
    "Condicionamento Físico": "bg-teal-soft/10 text-teal-700",
    Outros: "bg-slate-100 text-slate-600",
  };
  return map[objetivo] || "bg-slate-100 text-slate-600";
}
</script>

<template>
  <div class="flex flex-col min-h-screen">
    <!-- Header -->
    <header
      class="sticky top-0 z-10 bg-bg-light/95 backdrop-blur-sm px-6 md:px-10 py-6 flex flex-col gap-6"
    >
      <div class="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
        <div>
          <h2 class="text-3xl md:text-4xl font-extrabold text-slate-900 tracking-tight">
            Seus Alunos
          </h2>
          <p class="text-slate-500 text-base md:text-lg mt-1 font-light">
            Gerencie o progresso e o status de cada um.
          </p>
        </div>
        <button
          class="hidden md:flex items-center justify-center gap-2 bg-primary hover:bg-primary-dark text-white px-6 py-3 rounded-xl font-bold text-base shadow-sm hover:shadow-md transition-all transform hover:-translate-y-0.5"
        >
          <span class="material-symbols-outlined">add</span>
          <span>Novo Aluno</span>
        </button>
      </div>

      <!-- Search -->
      <div class="relative group max-w-xl">
        <div class="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none">
          <span
            class="material-symbols-outlined text-slate-400 group-focus-within:text-primary transition-colors"
          >
            search
          </span>
        </div>
        <input
          v-model="search"
          type="text"
          placeholder="Buscar aluno por nome..."
          aria-label="Buscar aluno"
          class="block w-full pl-12 pr-4 py-4 bg-white border-0 rounded-2xl text-slate-900 placeholder:text-slate-400 focus:ring-2 focus:ring-primary shadow-sm text-lg transition-all"
        />
      </div>
    </header>

    <!-- Content -->
    <div class="px-6 md:px-10 pb-10">
      <!-- Loading -->
      <div v-if="loading" class="flex items-center justify-center py-20">
        <div class="flex flex-col items-center gap-3">
          <div class="size-10 border-4 border-primary border-t-transparent rounded-full animate-spin"></div>
          <span class="text-slate-500 font-medium">Carregando alunos...</span>
        </div>
      </div>

      <!-- Error -->
      <div
        v-else-if="error"
        class="flex items-center justify-center py-20"
      >
        <div class="bg-red-50 text-red-700 px-6 py-4 rounded-xl border border-red-200 flex items-center gap-3">
          <span class="material-symbols-outlined">error</span>
          <span class="font-medium">{{ error }}</span>
        </div>
      </div>

      <!-- Empty -->
      <div
        v-else-if="filteredAlunos.length === 0 && !search"
        class="flex flex-col items-center justify-center py-20 gap-4"
      >
        <div class="size-20 rounded-full bg-slate-100 flex items-center justify-center">
          <span class="material-symbols-outlined text-4xl text-slate-400">group_off</span>
        </div>
        <p class="text-slate-500 text-lg font-medium">Nenhum aluno cadastrado ainda.</p>
        <button
          class="bg-primary text-white px-6 py-3 rounded-xl font-bold hover:bg-primary-dark transition-colors"
        >
          Cadastrar primeiro aluno
        </button>
      </div>

      <!-- No results -->
      <div
        v-else-if="filteredAlunos.length === 0 && search"
        class="flex flex-col items-center justify-center py-20 gap-3"
      >
        <span class="material-symbols-outlined text-4xl text-slate-300">search_off</span>
        <p class="text-slate-500 text-lg font-medium">
          Nenhum aluno encontrado para "<strong>{{ search }}</strong>"
        </p>
      </div>

      <!-- Cards Grid -->
      <div
        v-else
        class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 2xl:grid-cols-4 gap-6"
      >
        <article
          v-for="aluno in filteredAlunos"
          :key="aluno.id"
          class="bg-white rounded-2xl p-6 shadow-sm hover:shadow-md border border-slate-100 transition-all duration-200 flex flex-col gap-4 group cursor-pointer"
          @click="router.push(`/alunos/${aluno.id}`)"
        >
          <!-- Header -->
          <div class="flex items-start justify-between">
            <div class="flex gap-4">
              <div class="relative">
                <div
                  class="size-16 rounded-full bg-gradient-to-br from-primary to-lilac-soft flex items-center justify-center text-white text-lg font-bold shadow-sm"
                >
                  {{ getInitials(aluno.nome) }}
                </div>
                <div
                  class="absolute bottom-0 right-0 w-4 h-4 bg-teal-soft border-2 border-white rounded-full"
                  title="Ativo"
                ></div>
              </div>
              <div class="flex flex-col justify-center">
                <h3
                  class="text-xl font-bold text-slate-900 group-hover:text-primary transition-colors"
                >
                  {{ aluno.como_gosta_de_ser_chamada || aluno.nome }}
                </h3>
                <p class="text-sm text-slate-500 font-medium">{{ aluno.nome }}</p>
              </div>
            </div>
          </div>

          <div class="h-px bg-slate-100 w-full"></div>

          <!-- Info -->
          <div class="space-y-3">
            <div class="flex items-center gap-3 p-3 bg-slate-50 rounded-xl">
              <div class="bg-white p-2 rounded-lg shadow-sm text-primary">
                <span class="material-symbols-outlined text-[20px]">fitness_center</span>
              </div>
              <div class="flex flex-col">
                <span class="text-xs font-semibold text-slate-400 uppercase tracking-wide">Objetivo</span>
                <span
                  :class="['text-sm font-bold px-2 py-0.5 rounded-lg inline-block w-fit', getObjetivoColor(aluno.objetivo_treino)]"
                >
                  {{ aluno.objetivo_treino }}
                </span>
              </div>
            </div>

            <div class="flex items-center gap-3 p-3 bg-slate-50 rounded-xl">
              <div class="bg-white p-2 rounded-lg shadow-sm text-slate-600">
                <span class="material-symbols-outlined text-[20px]">monitor_weight</span>
              </div>
              <div class="flex flex-col">
                <span class="text-xs font-semibold text-slate-400 uppercase tracking-wide">Medidas</span>
                <span class="text-sm font-bold text-slate-700">
                  {{ aluno.peso_kg ? `${aluno.peso_kg} kg` : "—" }}
                  ·
                  {{ aluno.altura_m ? `${aluno.altura_m} m` : "—" }}
                </span>
              </div>
            </div>
          </div>
        </article>
      </div>
    </div>
  </div>
</template>
