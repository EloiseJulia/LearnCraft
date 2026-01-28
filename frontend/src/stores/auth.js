import { defineStore } from 'pinia';
import apiClient from '../utils/http';

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: JSON.parse(localStorage.getItem('user')) || null,
    token: localStorage.getItem('token') || null,
  }),
  getters: {
    isAuthenticated: (state) => !!state.token,
  },
  actions: {
    async login(username, password) {
      try {
        const params = new URLSearchParams();
        params.append('username', username);
        params.append('password', password);
        
        const response = await apiClient.post('/auth/token', params, {
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
        });
        
        this.token = response.data.access_token;
        localStorage.setItem('token', this.token);
        
        await this.fetchUser();
        return true;
      } catch (error) {
        console.error('Login failed:', error);
        throw error;
      }
    },
    async register(username, email, password) {
      try {
        await apiClient.post('/auth/register', { username, email, password });
        return true;
      } catch (error) {
        console.error('Registration failed:', error);
        throw error;
      }
    },
    async fetchUser() {
      try {
        const response = await apiClient.get('/users/me');
        // Handle API wrapper { status: "success", data: { ... } }
        this.user = response.data.data || response.data;
        localStorage.setItem('user', JSON.stringify(this.user));
      } catch (error) {
        console.error('Fetch user failed:', error);
      }
    },
    logout() {
      this.user = null;
      this.token = null;
      localStorage.removeItem('user');
      localStorage.removeItem('token');
      // Redirect to login is handled in router or component
    },
  },
});
