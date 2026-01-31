import { defineStore } from 'pinia';
import api from '../utils/http';

export const useLeaderboardStore = defineStore('leaderboard', {
  state: () => ({
    leaderboard: [],
    loading: false,
    error: null,
  }),
  actions: {
    async fetchLeaderboard() {
      this.loading = true;
      this.error = null;
      try {
        const response = await api.get('/leaderboard');
        this.leaderboard = response.data.data || response.data;
      } catch (e) {
        this.error = 'Failed to fetch leaderboard';
        console.error(this.error, e);
      } finally {
        this.loading = false;
      }
    },
  },
});
