<template>
  <div class="auth-container card">
    <h2>Welcome Back!</h2>
    <p class="subtitle">Log in to continue your journey.</p>
    <form @submit.prevent="handleLogin">
      <div class="form-group">
        <label for="username">Username</label>
        <input
          id="username"
          v-model="username"
          type="text"
          class="form-control"
          required
        />
      </div>
      <div class="form-group">
        <label for="password">Password</label>
        <input
          id="password"
          v-model="password"
          type="password"
          class="form-control"
          required
        />
      </div>
      <button type="submit" class="btn" style="width: 100%">Login</button>
    </form>
    <p v-if="error" class="error-message">{{ error }}</p>
    <div class="switch-auth">
      Don't have an account? <router-link to="/register">Sign Up</router-link>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { useAuthStore } from "../stores/auth";
import { useRouter } from "vue-router";

const username = ref("");
const password = ref("");
const error = ref(null);
const authStore = useAuthStore();
const router = useRouter();

const handleLogin = async () => {
  error.value = null;
  try {
    await authStore.login(username.value, password.value);
    router.push("/profile");
  } catch (err) {
    error.value = "Login failed. Please check your credentials.";
    console.error(err);
  }
};
</script>

<style scoped>
.subtitle {
  text-align: center;
  color: var(--text-color-secondary);
  margin-bottom: 2rem;
}
.error-message {
  color: var(--danger-color);
  text-align: center;
  margin-top: 1rem;
}
.switch-auth {
  text-align: center;
  margin-top: 1.5rem;
  font-size: 0.9rem;
}
.btn {
  margin-top: 1rem;
}
</style>
