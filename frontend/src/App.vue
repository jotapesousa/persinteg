<script setup lang="ts">
import AppSidebar from "@/components/AppSidebar.vue";
</script>

<template>
  <div class="flex min-h-screen overflow-hidden bg-bg-light">
    <AppSidebar />
    <main class="flex-1 overflow-y-auto overflow-x-hidden">
      <router-view />
    </main>
  </div>
</template>
