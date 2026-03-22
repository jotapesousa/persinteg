<script setup lang="ts">
import { useRouter } from "vue-router";

const router = useRouter();

// Mock data — esses dados virão de endpoints futuros
const agendaItems = [
  {
    hora: "15:00",
    status: "Confirmado",
    statusColor: "text-teal-600",
    dotColor: "bg-teal-soft",
    nome: "Rodrigo Almeida",
    tipo: "Treino A (Pernas)",
    tipoColor: "bg-teal-soft/10 text-teal-700",
    duracao: "60 min",
  },
  {
    hora: "16:30",
    status: "Pendente",
    statusColor: "text-lilac-soft",
    dotColor: "bg-lilac-soft",
    nome: "Mariana Costa",
    tipo: "Avaliação Física",
    tipoColor: "bg-lilac-soft/10 text-purple-700",
    duracao: "90 min",
  },
  {
    hora: "18:00",
    status: "Confirmado",
    statusColor: "text-teal-600",
    dotColor: "bg-coral-soft",
    nome: "Carlos Silva",
    tipo: "Treino B (Superiores)",
    tipoColor: "bg-coral-soft/10 text-rose-700",
    duracao: "60 min",
  },
];

const alerts = [
  {
    icon: "money_off",
    iconBg: "bg-alert-yellow/10 text-yellow-600",
    title: "Pagamento Atrasado",
    desc: "Ana Clara (Mensalidade Dez)",
    action: "Cobrar",
  },
  {
    icon: "event_busy",
    iconBg: "bg-coral-soft/10 text-coral-soft",
    title: "Avaliação Expirando",
    desc: "João Pedro (em 2 dias)",
    action: "Ver",
  },
];
</script>

<template>
  <div class="flex flex-col min-h-screen">
    <!-- Header -->
    <header class="px-6 py-8 md:px-10 flex flex-col md:flex-row md:items-end justify-between gap-4 max-w-[1400px] mx-auto w-full">
      <div>
        <h2 class="text-3xl md:text-4xl font-black text-slate-900 tracking-tight mb-2">
          Bom dia! 👋
        </h2>
        <div
          class="flex items-center gap-2 text-slate-600 bg-white px-4 py-2 rounded-full shadow-sm border border-slate-200 w-fit"
        >
          <span class="material-symbols-outlined text-primary">today</span>
          <span class="font-medium text-sm">
            Hoje: <strong>5 Treinos</strong> | <strong>2 Avaliações</strong>
          </span>
        </div>
      </div>
      <div class="flex gap-3">
        <button
          class="size-12 rounded-full bg-white flex items-center justify-center text-slate-600 shadow-sm border border-slate-200 hover:bg-slate-50 transition-colors relative"
        >
          <span class="absolute top-3 right-3 size-2.5 bg-red-500 border-2 border-white rounded-full"></span>
          <span class="material-symbols-outlined">notifications</span>
        </button>
        <button
          class="size-12 rounded-full bg-white flex items-center justify-center text-slate-600 shadow-sm border border-slate-200 hover:bg-slate-50 transition-colors"
        >
          <span class="material-symbols-outlined">search</span>
        </button>
      </div>
    </header>

    <!-- Content -->
    <div class="flex-1 px-6 md:px-10 pb-10 flex flex-col gap-8 max-w-[1400px] mx-auto w-full">
      <!-- Action Cards -->
      <section class="grid grid-cols-1 md:grid-cols-3 gap-6">
        <button
          class="group relative flex flex-col items-start justify-between p-6 h-48 rounded-2xl bg-teal-soft/10 border-2 border-teal-soft/30 hover:border-teal-soft hover:bg-teal-soft/20 transition-all duration-300 text-left"
          @click="router.push('/alunos')"
        >
          <div
            class="size-14 rounded-full bg-teal-soft text-white flex items-center justify-center shadow-md mb-4 group-hover:scale-110 transition-transform"
          >
            <span class="material-symbols-outlined text-3xl">person_add</span>
          </div>
          <div>
            <h3 class="text-2xl font-bold text-slate-800 mb-1">Cadastrar Aluno</h3>
            <p class="text-slate-600 text-sm font-medium">Adicionar novo perfil</p>
          </div>
          <div class="absolute top-4 right-4 opacity-0 group-hover:opacity-100 transition-opacity">
            <span class="material-symbols-outlined text-teal-600">arrow_forward</span>
          </div>
        </button>

        <button
          class="group relative flex flex-col items-start justify-between p-6 h-48 rounded-2xl bg-lilac-soft/10 border-2 border-lilac-soft/30 hover:border-lilac-soft hover:bg-lilac-soft/20 transition-all duration-300 text-left"
        >
          <div
            class="size-14 rounded-full bg-lilac-soft text-white flex items-center justify-center shadow-md mb-4 group-hover:scale-110 transition-transform"
          >
            <span class="material-symbols-outlined text-3xl">edit_document</span>
          </div>
          <div>
            <h3 class="text-2xl font-bold text-slate-800 mb-1">Criar Treino</h3>
            <p class="text-slate-600 text-sm font-medium">Montar nova ficha</p>
          </div>
          <div class="absolute top-4 right-4 opacity-0 group-hover:opacity-100 transition-opacity">
            <span class="material-symbols-outlined text-purple-600">arrow_forward</span>
          </div>
        </button>

        <button
          class="group relative flex flex-col items-start justify-between p-6 h-48 rounded-2xl bg-coral-soft/10 border-2 border-coral-soft/30 hover:border-coral-soft hover:bg-coral-soft/20 transition-all duration-300 text-left"
        >
          <div
            class="size-14 rounded-full bg-coral-soft text-white flex items-center justify-center shadow-md mb-4 group-hover:scale-110 transition-transform"
          >
            <span class="material-symbols-outlined text-3xl">attach_money</span>
          </div>
          <div>
            <h3 class="text-2xl font-bold text-slate-800 mb-1">Lançar Pagamento</h3>
            <p class="text-slate-600 text-sm font-medium">Registrar entrada</p>
          </div>
          <div class="absolute top-4 right-4 opacity-0 group-hover:opacity-100 transition-opacity">
            <span class="material-symbols-outlined text-rose-600">arrow_forward</span>
          </div>
        </button>
      </section>

      <!-- Main Split: Agenda + Finance/Alerts -->
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <!-- Agenda (2/3) -->
        <section class="lg:col-span-2 flex flex-col gap-4">
          <div class="flex items-center justify-between mb-2">
            <h3 class="text-xl font-bold text-slate-900 flex items-center gap-2">
              <span class="material-symbols-outlined text-primary">schedule</span>
              Agenda de Hoje
            </h3>
            <a class="text-primary text-sm font-bold hover:underline" href="#">Ver completa</a>
          </div>

          <div class="bg-white rounded-2xl p-6 shadow-sm border border-slate-200">
            <div class="flex flex-col">
              <div
                v-for="(item, idx) in agendaItems"
                :key="idx"
                class="flex group relative pl-4"
                :class="idx < agendaItems.length - 1 ? 'pb-8' : 'pb-0'"
              >
                <!-- Timeline line -->
                <div
                  v-if="idx < agendaItems.length - 1"
                  class="absolute left-0 top-2 bottom-0 w-1 bg-slate-100 rounded-full"
                ></div>
                <!-- Dot -->
                <div
                  :class="['absolute left-[-5px] top-2 size-3.5 rounded-full border-2 border-white z-10', item.dotColor]"
                ></div>
                <!-- Content -->
                <div
                  class="flex-1 flex flex-col sm:flex-row gap-4 ml-4 p-4 rounded-xl hover:bg-slate-50 transition-colors border border-transparent hover:border-slate-100"
                >
                  <div class="min-w-[80px]">
                    <span class="text-xl font-bold text-slate-900">{{ item.hora }}</span>
                    <p :class="['text-sm font-medium', item.statusColor]">{{ item.status }}</p>
                  </div>
                  <div class="flex-1">
                    <h4 class="text-lg font-bold text-slate-900 mb-1">{{ item.nome }}</h4>
                    <div class="flex flex-wrap gap-2">
                      <span
                        :class="['px-3 py-1 rounded-lg text-xs font-bold uppercase tracking-wider', item.tipoColor]"
                      >
                        {{ item.tipo }}
                      </span>
                      <span
                        class="px-3 py-1 rounded-lg bg-slate-100 text-slate-600 text-xs font-medium flex items-center gap-1"
                      >
                        <span class="material-symbols-outlined text-[14px]">timer</span>
                        {{ item.duracao }}
                      </span>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </section>

        <!-- Finance + Alerts (1/3) -->
        <section class="lg:col-span-1 flex flex-col gap-6">
          <!-- Finance Card -->
          <div class="bg-slate-900 rounded-2xl p-6 shadow-lg text-white relative overflow-hidden">
            <div
              class="absolute top-0 right-0 w-32 h-32 bg-primary opacity-20 rounded-full blur-3xl -mr-10 -mt-10 pointer-events-none"
            ></div>
            <div class="relative z-10">
              <div class="flex items-center gap-2 mb-6 opacity-80">
                <span class="material-symbols-outlined">trending_up</span>
                <h3 class="text-sm font-semibold uppercase tracking-wider">Faturamento Mensal</h3>
              </div>
              <div class="mb-4">
                <span class="text-4xl font-black block tracking-tight">R$ 4.250,00</span>
                <span class="text-sm text-emerald-400 font-medium flex items-center gap-1 mt-1">
                  <span class="material-symbols-outlined text-sm">arrow_upward</span>
                  +12% vs mês anterior
                </span>
              </div>
              <div class="w-full bg-white/10 h-2 rounded-full mb-2">
                <div class="bg-primary h-2 rounded-full w-[75%]"></div>
              </div>
              <div class="flex justify-between text-xs opacity-60">
                <span>Meta: R$ 5.500</span>
                <span>75%</span>
              </div>
            </div>
          </div>

          <!-- Alerts -->
          <div class="flex flex-col gap-4">
            <h3 class="text-xl font-bold text-slate-900 flex items-center gap-2 px-1">
              <span class="material-symbols-outlined text-alert-yellow">warning</span>
              Alertas Importantes
            </h3>
            <div
              v-for="(alert, idx) in alerts"
              :key="idx"
              class="bg-white rounded-2xl p-4 shadow-sm border border-slate-200 flex items-start gap-4"
            >
              <div :class="['size-10 rounded-full flex items-center justify-center shrink-0', alert.iconBg]">
                <span class="material-symbols-outlined">{{ alert.icon }}</span>
              </div>
              <div class="flex-1">
                <h4 class="text-base font-bold text-slate-900 leading-tight">{{ alert.title }}</h4>
                <p class="text-sm text-slate-500 mt-1">{{ alert.desc }}</p>
              </div>
              <button class="text-primary font-bold text-sm hover:underline">{{ alert.action }}</button>
            </div>
          </div>
        </section>
      </div>
    </div>
  </div>
</template>
