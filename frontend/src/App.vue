<template>
  <div id="app-container">
    <header class="main-header">
      <div class="logo">LearnCraft</div>
      <nav class="nav-links">
        <router-link to="/">Home</router-link>
        <router-link to="/badges">Badges</router-link>
        <router-link to="/leaderboard">Leaderboard</router-link>
        <router-link v-if="authStore.user?.is_admin" to="/admin"
          >Admin</router-link
        >
      </nav>
      <div class="user-actions">
        <template v-if="!authStore.isAuthenticated">
          <router-link to="/login" class="btn btn-secondary">Login</router-link>
          <router-link to="/register" class="btn">Sign Up</router-link>
        </template>
        <template v-else>
          <router-link to="/profile" class="profile-link">
            Welcome, {{ authStore.user.username }}
          </router-link>
          <button @click="logout" class="btn btn-secondary btn-sm">
            Logout
          </button>
        </template>
      </div>
    </header>
    <main>
      <router-view />
    </main>
  </div>
</template>

<script setup>
import { useAuthStore } from "./stores/auth";
import { useRouter } from "vue-router";
import { onMounted } from "vue";
import "./assets/main.css";

const authStore = useAuthStore();
const router = useRouter();

const logout = () => {
  authStore.logout();
  router.push("/login");
};

onMounted(() => {
  // This will check if the user is already logged in when the app loads
  // You might want to add a check for token validity here
  if (localStorage.getItem("token")) {
    authStore.fetchUser();
  }
});
</script>

<style scoped>
#app-container {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
  background-color: var(--background-color);
}

.main-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1rem 2rem;
  background-color: var(--surface-color);
  box-shadow: var(--shadow-md);
  position: sticky;
  top: 0;
  z-index: 1000;
}

.logo {
  font-size: 1.8rem;
  font-weight: 700;
  color: var(--primary-color);
}

.nav-links {
  display: flex;
  gap: 2rem;
}

.nav-links a {
  font-weight: 600;
  color: var(--text-color-secondary);
  padding-bottom: 5px;
  border-bottom: 3px solid transparent;
  transition:
    color 0.3s,
    border-bottom-color 0.3s;
}

.nav-links a:hover,
.nav-links a.router-link-exact-active {
  color: var(--primary-color);
  border-bottom-color: var(--primary-color);
}

.user-actions {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.profile-link {
  font-weight: 600;
  color: var(--text-color);
}

main {
  flex: 1;
  padding: 2rem;
  max-width: 1200px;
  margin: 0 auto;
  width: 100%;
}
</style>
