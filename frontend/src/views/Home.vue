<template>
  <div class="home-container">
    <div class="hero-section">
      <h1>Welcome to LearnCraft</h1>
      <p class="subtitle">
        The modern peer-to-peer learning platform for student societies.
      </p>
      <div class="cta-buttons">
        <router-link to="/register" class="btn">Get Started</router-link>
        <router-link to="/badges" class="btn btn-secondary"
          >Explore Badges</router-link
        >
      </div>
    </div>

    <div class="features-section">
      <h2>Why LearnCraft?</h2>
      <div class="features-grid">
        <div class="feature-card">
          <h3>Gamified Learning</h3>
          <p>Earn badges, climb the leaderboard, and make learning fun.</p>
        </div>
        <div class="feature-card">
          <h3>Community Driven</h3>
          <p>Connect with peers, share knowledge, and grow together.</p>
        </div>
        <div class="feature-card">
          <h3>Skill Tracking</h3>
          <p>Showcase your achievements and build your profile.</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup></script>

<style scoped>
.home-container {
  text-align: center;
}

.hero-section {
  padding: 4rem 2rem;
  background: linear-gradient(
    135deg,
    rgba(74, 144, 226, 0.1),
    rgba(80, 227, 194, 0.1)
  );
  border-radius: var(--border-radius);
  margin-bottom: 3rem;
}

h1 {
  font-size: 3rem;
  font-weight: 700;
}

.subtitle {
  font-size: 1.25rem;
  color: var(--text-color-secondary);
  margin-bottom: 2rem;
}

.cta-buttons {
  display: flex;
  justify-content: center;
  gap: 1rem;
}

.features-section {
  margin-bottom: 3rem;
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 1.5rem;
  margin-top: 2rem;
}

.feature-card {
  background-color: var(--surface-color);
  padding: 2rem;
  border-radius: var(--border-radius);
  box-shadow: var(--shadow-sm);
  transition:
    transform 0.2s,
    box-shadow 0.2s;
}

.feature-card:hover {
  transform: translateY(-5px);
  box-shadow: var(--shadow-md);
}

.feature-card h3 {
  color: var(--primary-color);
  margin-bottom: 0.5rem;
}
</style>
