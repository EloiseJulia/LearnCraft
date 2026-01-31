<template>
  <div class="leaderboard-container">
    <h2>Community Leaderboard</h2>
    <p class="subtitle">
      See who's leading the pack in the LearnCraft community.
    </p>
    <div class="card">
      <table class="table">
        <thead>
          <tr>
            <th>Rank</th>
            <th>Student</th>
            <th>Badges Earned</th>
          </tr>
        </thead>
        <tbody>
          <template v-for="(entry, index) in leaderboard" :key="entry.id">
            <tr @click="toggleUserBadges(entry.id)" class="user-row">
              <td class="rank-cell">
                <span class="rank" :class="getRankClass(index + 1)">{{
                  index + 1
                }}</span>
              </td>
              <td>{{ entry.username }}</td>
              <td>{{ entry.badge_count }}</td>
            </tr>
            <tr v-if="expandedUser === entry.id" class="expanded-row">
              <td colspan="3">
                <div v-if="loadingBadges" class="loading-badges">
                  Loading badges...
                </div>
                <div
                  v-else-if="userBadges[entry.id]?.length > 0"
                  class="user-badges-grid"
                >
                  <div
                    v-for="badge in userBadges[entry.id]"
                    :key="badge.id"
                    class="badge-item"
                  >
                    <img
                      :src="badge.icon"
                      :alt="badge.name"
                      class="badge-icon"
                    />
                    <div class="badge-details">
                      <div class="badge-name-container">
                        <span class="badge-name">{{ badge.name }}</span>
                        <span v-if="badge.count > 1" class="badge-count-chip"
                          >x{{ badge.count }}</span
                        >
                      </div>
                      <ul class="badge-dates-list">
                        <li v-for="date in badge.awarded_dates" :key="date">
                          {{ formatDate(date) }}
                        </li>
                      </ul>
                    </div>
                  </div>
                </div>
                <div v-else class="no-badges">This user has no badges.</div>
              </td>
            </tr>
          </template>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { storeToRefs } from "pinia";
import { useLeaderboardStore } from "../../../stores/leaderboard";
import api from "../../../utils/http";

const leaderboardStore = useLeaderboardStore();
const { leaderboard } = storeToRefs(leaderboardStore);

const expandedUser = ref(null);
const userBadges = ref({});
const loadingBadges = ref(false);

onMounted(() => {
  leaderboardStore.fetchLeaderboard();
});

const toggleUserBadges = async (userId) => {
  if (expandedUser.value === userId) {
    expandedUser.value = null;
  } else {
    // If the user has no badges, don't try to fetch them.
    const user = leaderboard.value.find((u) => u.id === userId);
    if (user && user.badge_count === 0) {
      userBadges.value[userId] = [];
      expandedUser.value = userId;
      return;
    }

    expandedUser.value = userId;
    // Only fetch if not already fetched
    if (!userBadges.value[userId]) {
      loadingBadges.value = true;
      try {
        const response = await api.get(`/leaderboard/user/${userId}`);
        userBadges.value[userId] = response.data.data;
      } catch (e) {
        console.error(`Failed to fetch badges for user ${userId}`, e);
        userBadges.value[userId] = []; // Cache empty result on error
      } finally {
        loadingBadges.value = false;
      }
    }
  }
};

const formatDate = (dateString) => {
  const options = { year: "numeric", month: "long", day: "numeric" };
  return new Date(dateString).toLocaleDateString(undefined, options);
};

onMounted(() => {
  leaderboardStore.fetchLeaderboard();
});

const getRankClass = (rank) => {
  if (rank === 1) return "rank-gold";
  if (rank === 2) return "rank-silver";
  if (rank === 3) return "rank-bronze";
  return "";
};
</script>

<style scoped>
.subtitle {
  text-align: center;
  color: var(--text-color-secondary);
  margin-bottom: 2rem;
  font-size: 1.1rem;
}

.user-row {
  cursor: pointer;
}

.rank-cell {
  width: 80px;
  text-align: center;
}

.rank {
  display: inline-block;
  width: 40px;
  height: 40px;
  line-height: 40px;
  border-radius: 50%;
  font-weight: bold;
  color: white;
  background-color: #6c757d;
}

.rank-gold {
  background-color: #ffc107;
}
.rank-silver {
  background-color: #c0c0c0;
}
.rank-bronze {
  background-color: #cd7f32;
}

.expanded-row td {
  padding: 1rem;
  background-color: #f8f9fa;
}

.user-badges-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
  gap: 1rem;
}

.badge-item {
  display: flex;
  align-items: center;
  gap: 1rem;
  background: white;
  padding: 0.75rem;
  border-radius: var(--border-radius);
  box-shadow: var(--shadow-sm);
}

.badge-icon {
  width: 40px;
  height: 40px;
}

.badge-details {
  display: flex;
  flex-direction: column;
}

.badge-name {
  font-weight: 600;
}

.badge-name-container {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  margin-bottom: 0.5rem;
}

.badge-count-chip {
  background-color: var(--primary-color);
  color: white;
  padding: 0.1rem 0.5rem;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: bold;
}

.badge-dates-list {
  list-style-type: none;
  padding-left: 0;
  margin: 0;
  font-size: 0.9rem;
  color: var(--text-color-secondary);
}

.badge-dates-list li {
  margin-bottom: 0.25rem;
}

.loading-badges,
.no-badges {
  padding: 1rem;
  text-align: center;
  color: var(--text-color-secondary);
}
</style>
