<template>
  <div class="profile-container" v-if="authStore.user">
    <div class="profile-header card">
      <h2>User Profile</h2>
      <div class="profile-info">
        <p><strong>Username:</strong> {{ authStore.user.username }}</p>
        <p><strong>Email:</strong> {{ authStore.user.email }}</p>
        <p>
          <strong>Role:</strong>
          <span :class="roleClass">{{
            authStore.user.is_admin ? "Administrator" : "Member"
          }}</span>
        </p>
      </div>
    </div>

    <div class="profile-content">
      <div class="card">
        <h3>My Badges</h3>
        <div v-if="myBadges.length > 0" class="badges-grid">
          <div v-for="badge in myBadges" :key="badge.id" class="badge-item">
            <img :src="badge.icon_url" :alt="badge.name" class="badge-icon" />
            <div class="badge-info">
              <h4>{{ badge.name }}</h4>
              <p>{{ badge.description }}</p>
            </div>
          </div>
        </div>
        <p v-else>
          You haven't earned any badges yet.
          <router-link to="/badges">Explore badges</router-link> to see what you
          can achieve!
        </p>
      </div>
    </div>
  </div>
  <div v-else class="loading">
    <p>Loading profile...</p>
  </div>
</template>

<script setup>
import { useAuthStore } from "../stores/auth";
import { onMounted, ref, computed } from "vue";
import api from "../utils/http";

const authStore = useAuthStore();
const myBadges = ref([]);

const fetchMyBadges = async () => {
  try {
    const response = await api.get("/badges/my");
    if (response.data.status === "success") {
      myBadges.value = response.data.data;
    }
  } catch (error) {
    console.error("Failed to fetch my badges:", error);
  }
};

onMounted(() => {
  if (!authStore.user) {
    authStore.fetchUser().then(() => {
      fetchMyBadges();
    });
  } else {
    fetchMyBadges();
  }
});

const roleClass = computed(() => ({
  "role-admin": authStore.user?.is_admin,
  "role-member": !authStore.user?.is_admin,
}));
</script>

<style scoped>
.profile-container {
  display: grid;
  grid-template-columns: 1fr;
  gap: 2rem;
}

.profile-header {
  text-align: center;
}

.profile-info p {
  margin: 0.5rem 0;
  font-size: 1.1rem;
}

.role-admin {
  color: var(--danger-color);
  font-weight: bold;
}

.role-member {
  color: var(--success-color);
  font-weight: bold;
}

.badges-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
  gap: 1.5rem;
}

.badge-item {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1rem;
  background-color: #f8f9fa;
  border-radius: var(--border-radius);
}

.badge-icon {
  width: 50px;
  height: 50px;
}

.badge-info h4 {
  margin: 0 0 0.25rem 0;
  color: var(--primary-color);
}

.badge-info p {
  margin: 0;
  font-size: 0.9rem;
  color: var(--text-color-secondary);
}

.loading {
  text-align: center;
  padding: 2rem;
}
</style>
