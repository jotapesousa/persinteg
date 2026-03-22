import { createRouter, createWebHistory } from "vue-router";

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: "/",
      name: "dashboard",
      component: () => import("@/views/DashboardView.vue"),
    },
    {
      path: "/alunos",
      name: "alunos",
      component: () => import("@/views/AlunosListView.vue"),
    },
    {
      path: "/alunos/:id",
      name: "aluno-detail",
      component: () => import("@/views/AlunoDetailView.vue"),
      props: true,
    },
  ],
});

export default router;
