<template>
  <div class="badge-detail" v-if="badge">
    <h1>{{ badge.name }}</h1>
    <p>{{ badge.description }}</p>
    <div v-if="badge.earners && badge.earners.length">
      <h3>Earned by:</h3>
      <ul>
        <li v-for="earner in badge.earners" :key="earner.id">
          {{ earner.username }}
        </li>
      </ul>
    </div>
  </div>
  <div v-else>Loading...</div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { useRoute } from "vue-router";
import apiClient from "../../../utils/http";

const route = useRoute();
const badge = ref(null);

onMounted(async () => {
  try {
    const id = route.params.id;
    const response = await apiClient.get(`/badges/${id}`);
    badge.value = response.data.data || response.data;
  } catch (error) {
    console.error("Failed to fetch badge details", error);
  }
});
</script>
