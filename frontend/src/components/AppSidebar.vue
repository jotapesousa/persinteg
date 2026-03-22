<script setup lang="ts">
import { computed } from "vue";
import { useRoute } from "vue-router";

const route = useRoute();

const navItems = [
  { icon: "dashboard", label: "Painel", to: "/" },
  { icon: "groups", label: "Alunos", to: "/alunos" },
  { icon: "exercise", label: "Treinos", to: "#" },
  { icon: "calendar_month", label: "Agenda", to: "#" },
  { icon: "payments", label: "Financeiro", to: "#" },
];

function isActive(to: string): boolean {
  if (to === "/") return route.path === "/";
  return route.path.startsWith(to);
}
</script>

<template>
  <aside
    class="w-20 lg:w-64 bg-white border-r border-slate-200 flex flex-col items-center lg:items-stretch py-8 shrink-0 h-screen sticky top-0 z-20 transition-all duration-300"
  >
    <!-- Logo -->
    <div class="px-4 mb-10 flex items-center justify-center lg:justify-start gap-3">
      <div
        class="size-10 rounded-xl bg-gradient-to-br from-primary to-primary-dark flex items-center justify-center text-white shrink-0 shadow-lg shadow-primary/30"
      >
        <span class="material-symbols-outlined text-2xl">fitness_center</span>
      </div>
      <div class="hidden lg:flex flex-col">
        <h1 class="text-slate-900 text-lg font-bold leading-none tracking-tight">
          PersInt
        </h1>
        <span class="text-slate-500 text-xs font-medium mt-1">Gestão Fitness</span>
      </div>
    </div>

    <!-- Nav -->
    <nav class="flex-1 flex flex-col gap-2 px-3 w-full">
      <router-link
        v-for="item in navItems"
        :key="item.to"
        :to="item.to"
        :class="[
          'group flex items-center gap-3 px-3 py-3 rounded-xl transition-all font-medium',
          isActive(item.to)
            ? 'bg-primary/10 text-primary font-semibold'
            : 'text-slate-600 hover:bg-slate-100',
        ]"
      >
        <span
          :class="[
            'material-symbols-outlined text-[28px] transition-colors',
            isActive(item.to) ? 'text-primary' : 'text-slate-400 group-hover:text-primary',
          ]"
        >
          {{ item.icon }}
        </span>
        <span class="hidden lg:block text-base">{{ item.label }}</span>
      </router-link>
    </nav>

    <!-- User Profile -->
    <div class="mt-auto px-3 w-full">
      <div
        class="flex items-center gap-3 p-2 rounded-xl border border-slate-100 bg-slate-50"
      >
        <div
          class="size-10 rounded-full bg-gradient-to-br from-primary to-lilac-soft shrink-0 flex items-center justify-center text-white font-bold text-sm"
        >
          PT
        </div>
        <div class="hidden lg:flex flex-col overflow-hidden">
          <span class="text-sm font-bold text-slate-900 truncate">Personal Trainer</span>
          <span class="text-xs text-slate-500 truncate">Configurações</span>
        </div>
      </div>
    </div>
  </aside>
</template>
