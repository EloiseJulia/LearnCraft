<template>
  <div class="admin-dashboard">
    <h2>Admin Dashboard</h2>
    <div v-if="loading" class="loading">Loading...</div>
    <div v-else class="card">
      <table class="table">
        <thead>
          <tr>
            <th>ID</th>
            <th>Username</th>
            <th>Email</th>
            <th>Role</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="user in users" :key="user.id">
            <td>{{ user.id }}</td>
            <td>{{ user.username }}</td>
            <td>{{ user.email }}</td>
            <td>
              <span
                :class="[
                  'badge',
                  user.is_admin ? 'badge-admin' : 'badge-member',
                ]"
              >
                {{ user.is_admin ? "Admin" : "Member" }}
              </span>
            </td>
            <td>
              <button @click="openBadgeModal(user)" class="btn btn-sm">
                Award Badge
              </button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Modal for awarding badge -->
    <div v-if="selectedUser" class="modal-overlay" @click.self="closeModal">
      <div class="modal-content card">
        <h3>Award Badge to {{ selectedUser.username }}</h3>
        <div class="form-group">
          <label for="badge-select">Select a badge:</label>
          <select
            id="badge-select"
            v-model="selectedBadgeId"
            class="form-control"
          >
            <option disabled :value="null">Please select one</option>
            <option v-for="badge in badges" :key="badge.id" :value="badge.id">
              {{ badge.name }}
            </option>
          </select>
        </div>
        <div class="modal-actions">
          <button @click="closeModal" class="btn btn-secondary">Cancel</button>
          <button @click="awardBadge" class="btn" :disabled="!selectedBadgeId">
            Confirm
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import api from "../../../utils/http";

const users = ref([]);
const badges = ref([]);
const loading = ref(true);
const selectedUser = ref(null);
const selectedBadgeId = ref(null);

const fetchUsers = async () => {
  try {
    const response = await api.get("/admin/users");
    users.value = response.data.data;
  } catch (e) {
    console.error("Failed to fetch users", e);
  }
};

const fetchBadges = async () => {
  try {
    const response = await api.get("/badges");
    badges.value = response.data.data;
  } catch (e) {
    console.error("Failed to fetch badges", e);
  }
};

const openBadgeModal = (user) => {
  selectedUser.value = user;
  selectedBadgeId.value = null;
  if (badges.value.length === 0) {
    fetchBadges();
  }
};

const closeModal = () => {
  selectedUser.value = null;
};

const awardBadge = async () => {
  if (!selectedBadgeId.value) return;
  try {
    await api.post("/badges/award", {
      user_id: selectedUser.value.id,
      badge_id: selectedBadgeId.value,
    });
    // Ideally, show a toast notification instead of an alert
    alert("Badge awarded successfully!");
    closeModal();
  } catch (e) {
    console.error("Failed to award badge", e);
    alert("Failed to award badge. " + (e.response?.data?.detail || ""));
  }
};

onMounted(async () => {
  loading.value = true;
  await fetchUsers();
  loading.value = false;
});
</script>

<style scoped>
.badge {
  padding: 0.25em 0.6em;
  border-radius: var(--border-radius);
  color: white;
  font-size: 0.8rem;
  font-weight: 600;
}
.badge-admin {
  background-color: var(--danger-color);
}
.badge-member {
  background-color: var(--success-color);
}

.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.6);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1001;
}

.modal-content {
  width: 90%;
  max-width: 500px;
  padding: 2rem;
}

.modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 1rem;
  margin-top: 1.5rem;
}
</style>
