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
            <td class="actions-cell">
              <button @click="openBadgeModal(user, 'award')" class="btn btn-sm">
                Award Badge
              </button>
              <button
                @click="openBadgeModal(user, 'remove')"
                class="btn btn-sm btn-danger"
              >
                Remove Badge
              </button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Modal for awarding/removing badge -->
    <div v-if="selectedUser" class="modal-overlay" @click.self="closeModal">
      <div class="modal-content card">
        <h3>{{ modalTitle }}</h3>
        <div class="form-group">
          <label for="badge-select">Select a badge:</label>
          <select
            id="badge-select"
            v-model="selectedBadgeId"
            class="form-control"
          >
            <option disabled :value="null">Please select one</option>
            <option
              v-for="badge in badgeListForModal"
              :key="badge.id"
              :value="badge.id"
            >
              {{ badge.name }}
            </option>
          </select>
        </div>
        <div class="modal-actions">
          <button @click="closeModal" class="btn btn-secondary">Cancel</button>
          <button
            @click="handleBadgeAction"
            class="btn"
            :class="{ 'btn-danger': modalMode === 'remove' }"
            :disabled="!selectedBadgeId"
          >
            Confirm
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from "vue";
import api from "../../../utils/http";
import { useLeaderboardStore } from "../../../stores/leaderboard";

const leaderboardStore = useLeaderboardStore();

const users = ref([]);
const allBadges = ref([]);
const userBadges = ref({}); // Store badges per user
const loading = ref(true);
const selectedUser = ref(null);
const selectedBadgeId = ref(null);
const modalMode = ref("award"); // 'award' or 'remove'

const fetchUsers = async () => {
  try {
    const response = await api.get("/admin/users");
    users.value = response.data.data;
  } catch (e) {
    console.error("Failed to fetch users", e);
  }
};

const fetchAllBadges = async () => {
  try {
    const response = await api.get("/badges");
    allBadges.value = response.data.data;
  } catch (e) {
    console.error("Failed to fetch all badges", e);
  }
};

const fetchUserBadges = async (userId) => {
  // Always refetch user's badges to get the most current list
  try {
    // Ensure all badges are available for ID mapping
    if (allBadges.value.length === 0) {
      await fetchAllBadges();
    }
    const response = await api.get(`/leaderboard/user/${userId}`);
    userBadges.value[userId] = response.data.data
      .map((b) => {
        const fullBadge = allBadges.value.find((ab) => ab.name === b.name);
        return { ...b, id: fullBadge?.id };
      })
      .filter((b) => b.id); // Filter out any badges that couldn't be mapped
  } catch (e) {
    console.error(`Failed to fetch badges for user ${userId}`, e);
    userBadges.value[userId] = []; // Set to empty on error
  }
};

const openBadgeModal = async (user, mode) => {
  selectedUser.value = user;
  modalMode.value = mode;
  selectedBadgeId.value = null;

  // Ensure the master list of all badges is loaded
  if (allBadges.value.length === 0) {
    await fetchAllBadges();
  }

  // If removing, we need the specific badges the user owns
  if (mode === "remove") {
    await fetchUserBadges(user.id);
  }
};

const closeModal = () => {
  selectedUser.value = null;
};

const modalTitle = computed(() => {
  if (!selectedUser.value) return "";
  return modalMode.value === "award"
    ? `Award Badge to ${selectedUser.value.username}`
    : `Remove Badge from ${selectedUser.value.username}`;
});

const badgeListForModal = computed(() => {
  if (modalMode.value === "remove") {
    return userBadges.value[selectedUser.value.id] || [];
  }
  return allBadges.value;
});

const handleBadgeAction = async () => {
  if (!selectedBadgeId.value) return;

  const endpoint =
    modalMode.value === "award" ? "/badges/award" : "/badges/remove";
  const actionText = modalMode.value === "award" ? "awarded" : "removed";

  try {
    await api.post(endpoint, {
      user_id: selectedUser.value.id,
      badge_id: selectedBadgeId.value,
    });
    alert(`Badge ${actionText} successfully!`);

    // Re-fetch leaderboard data after action
    leaderboardStore.fetchLeaderboard();

    closeModal();
  } catch (e) {
    console.error(`Failed to ${modalMode.value} badge`, e);
    alert(
      `Failed to ${modalMode.value} badge. ` + (e.response?.data?.detail || ""),
    );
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
  background-color: var(--accent-color);
}
.badge-member {
  background-color: var(--secondary-color);
}

.actions-cell {
  display: flex;
  gap: 0.5rem;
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
