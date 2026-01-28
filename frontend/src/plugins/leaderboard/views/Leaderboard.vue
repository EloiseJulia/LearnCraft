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
          <tr v-for="(entry, index) in leaderboard" :key="entry.id">
            <td class="rank-cell">
              <span class="rank" :class="getRankClass(index + 1)">{{
                index + 1
              }}</span>
            </td>
            <td>{{ entry.username }}</td>
            <td>{{ entry.badge_count }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import api from "../../../utils/http";

const leaderboard = ref([]);

onMounted(async () => {
  try {
    const response = await api.get("/leaderboard");
    leaderboard.value = response.data.data || response.data;
  } catch (e) {
    console.error("Failed to fetch leaderboard", e);
  }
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
</style>
