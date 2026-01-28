<template>
  <div class="badge-catalog">
    <h2>Badge Gallery</h2>
    <p class="subtitle">
      Explore the achievements you can unlock in the LearnCraft community.
    </p>
    <div v-if="loading" class="loading">Loading...</div>
    <div v-else class="badge-grid">
      <div
        v-for="badge in badges"
        :key="badge.id"
        class="badge-card card"
        :class="{ owned: isOwned(badge.id) }"
      >
        <div class="badge-icon-wrapper">
          <img
            :src="badge.icon_url || '/default-badge-icon.svg'"
            :alt="badge.name"
            class="badge-icon"
          />
        </div>
        <h3>{{ badge.name }}</h3>
        <p>{{ badge.description }}</p>
        <div
          class="status-tag"
          :class="isOwned(badge.id) ? 'owned-tag' : 'locked-tag'"
        >
          {{ isOwned(badge.id) ? "Unlocked" : "Locked" }}
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import api from "../../../utils/http";
import { useAuthStore } from "../../../stores/auth";

const authStore = useAuthStore();
const badges = ref([]);
const myBadgeIds = ref(new Set());
const loading = ref(true);

const fetchBadges = async () => {
  try {
    const res = await api.get("/badges");
    badges.value = res.data.data;
  } catch (e) {
    console.error("Error fetching badges", e);
  }
};

const fetchMyBadges = async () => {
  if (!authStore.isAuthenticated) return;
  try {
    const res = await api.get("/badges/my");
    const ids = res.data.data.map((userBadge) => userBadge.badge.id);
    myBadgeIds.value = new Set(ids);
  } catch (e) {
    console.error("Error fetching my badges", e);
  }
};

const isOwned = (badgeId) => {
  return myBadgeIds.value.has(badgeId);
};

onMounted(async () => {
  loading.value = true;
  await Promise.all([fetchBadges(), fetchMyBadges()]);
  loading.value = false;
});
</script>

<style scoped>
.subtitle {
  text-align: center;
  color: var(--text-color-secondary);
  margin-bottom: 2rem;
  font-size: 1.1rem;
}

.badge-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 1.5rem;
}

.badge-card {
  text-align: center;
  padding: 1.5rem;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.badge-card.owned {
  border-color: var(--secondary-color);
  background-color: #f0fcf9;
}

.badge-icon-wrapper {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  background-color: #e9ecef;
  display: flex;
  justify-content: center;
  align-items: center;
  margin-bottom: 1rem;
  box-shadow: var(--shadow-sm);
}

.badge-card.owned .badge-icon-wrapper {
  background-color: var(--secondary-color);
}

.badge-icon {
  width: 50px;
  height: 50px;
  object-fit: contain;
}

.badge-card h3 {
  margin-bottom: 0.5rem;
  font-size: 1.1rem;
}

.badge-card p {
  font-size: 0.9rem;
  color: var(--text-color-secondary);
  flex-grow: 1;
  margin-bottom: 1rem;
}

.status-tag {
  font-size: 0.8rem;
  font-weight: 600;
  padding: 0.3rem 0.8rem;
  border-radius: 50px;
  text-transform: uppercase;
}

.locked-tag {
  background-color: #e9ecef;
  color: #6c757d;
}

.owned-tag {
  background-color: var(--secondary-color);
  color: #fff;
}
</style>
