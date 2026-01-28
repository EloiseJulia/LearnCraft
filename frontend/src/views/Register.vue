<template>
  <div class="auth-container card">
    <h2>Create Your Account</h2>
    <p class="subtitle">Join LearnCraft and start your learning adventure.</p>
    <form @submit.prevent="handleRegister">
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
        <label for="email">Email</label>
        <input
          id="email"
          v-model="email"
          type="email"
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
      <button type="submit" class="btn" style="width: 100%">Register</button>
    </form>
    <p v-if="error" class="error-message">{{ error }}</p>
    <div class="switch-auth">
      Already have an account? <router-link to="/login">Log In</router-link>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { useAuthStore } from "../stores/auth";
import { useRouter } from "vue-router";

const username = ref("");
const email = ref("");
const password = ref("");
const error = ref(null);
const authStore = useAuthStore();
const router = useRouter();

const handleRegister = async () => {
  error.value = null;
  try {
    await authStore.register(username.value, email.value, password.value);
    // Consider showing a success message instead of an alert
    router.push("/login?registered=true");
  } catch (err) {
    error.value = "Registration failed. Please try again.";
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
