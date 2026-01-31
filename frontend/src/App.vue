<template>
  <div id="app-container">
    <header class="main-header">
      <div class="header-content">
        <div class="logo">LearnCraft</div>
        <nav class="nav-links">
          <router-link to="/">Home</router-link>
          <router-link to="/badges">Badges</router-link>
          <router-link to="/leaderboard">Leaderboard</router-link>
          <router-link v-if="authStore.isAuthenticated" to="/ai-assistant"
            >AI Assistant</router-link
          >
          <router-link v-if="authStore.user?.is_admin" to="/admin"
            >Admin</router-link
          >
        </nav>
        <div class="user-actions">
          <template v-if="!authStore.isAuthenticated">
            <router-link to="/login" class="btn btn-secondary btn-sm"
              >Login</router-link
            >
            <router-link to="/register" class="btn btn-sm">Sign Up</router-link>
          </template>
          <template v-else>
            <router-link to="/profile" class="profile-link">
              <span class="avatar-placeholder">{{
                authStore.user.username.charAt(0).toUpperCase()
              }}</span>
              {{ authStore.user.username }}
            </router-link>
            <button @click="logout" class="btn btn-secondary btn-sm">
              Logout
            </button>
          </template>
        </div>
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
  background-color: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
  border-bottom: 1px solid var(--border-color);
  position: sticky;
  top: 0;
  z-index: 1000;
  box-shadow: var(--shadow-sm);
}

.header-content {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0.75rem 2rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.logo {
  font-size: 1.5rem;
  font-weight: 800;
  letter-spacing: -0.05em;
  background: linear-gradient(
    135deg,
    var(--primary-color),
    var(--accent-color)
  );
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  cursor: pointer;
}

.nav-links {
  display: flex;
  gap: 2rem;
  align-items: center;
}

.nav-links a {
  font-weight: 500;
  color: var(--text-secondary);
  position: relative;
  padding: 0.5rem 0;
  font-size: 0.95rem;
  transition: color 0.2s ease;
}

.nav-links a:hover,
.nav-links a.router-link-active {
  color: var(--text-primary);
}

.nav-links a::after {
  content: "";
  position: absolute;
  bottom: 0;
  left: 0;
  width: 0;
  height: 2px;
  background-color: var(--primary-color);
  transition: width 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  border-radius: 2px;
}

.nav-links a:hover::after,
.nav-links a.router-link-active::after {
  width: 100%;
}

.user-actions {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.profile-link {
  font-weight: 500;
  color: var(--text-primary);
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.25rem 0.5rem;
  border-radius: var(--border-radius-md);
  transition: background-color 0.2s;
}

.profile-link:hover {
  background-color: #f3f4f6;
  text-decoration: none;
}

.avatar-placeholder {
  width: 28px;
  height: 28px;
  background-color: var(--primary-color);
  color: white;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.8rem;
  font-weight: 600;
}
</style>
