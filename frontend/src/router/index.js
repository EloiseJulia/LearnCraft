import { createRouter, createWebHistory } from 'vue-router';
import { useAuthStore } from '../stores/auth';
import Home from '../views/Home.vue';
import Login from '../views/Login.vue';
import Register from '../views/Register.vue';
import pluginConfig from '../plugins.json';

const routes = [
  { path: '/', name: 'Home', component: Home },
  { path: '/login', name: 'Login', component: Login },
  { path: '/register', name: 'Register', component: Register },
  { 
    path: '/profile', 
    name: 'Profile', 
    component: () => import('../views/Profile.vue'),
    meta: { requiresAuth: true }
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

// Dynamic Plugin Loading
const loadPlugins = async () => {
  const plugins = pluginConfig.plugins;
  for (const pluginName of plugins) {
    try {
      // Assuming plugins are located in src/plugins/<name>/index.js
      // Vite dynamic import must be relative or alias
      const pluginModule = await import(`../plugins/${pluginName}/index.js`);
      
      if (pluginModule.default && pluginModule.default.routes) {
        pluginModule.default.routes.forEach(route => {
          router.addRoute(route);
        });
        console.log(`Loaded plugin routes: ${pluginName}`);
      }
    } catch (e) {
      console.error(`Failed to load plugin: ${pluginName}`, e);
    }
  }
};

router.beforeEach(async (to, from, next) => {
  const authStore = useAuthStore();
  
  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    next('/login');
  } else if (to.meta.requiresAdmin && (!authStore.user || !authStore.user.is_admin)) {
     // Ideally show a 403 page or redirect home
     next('/'); 
  } else {
    next();
  }
});

// Wait for plugins to be loaded before mounting app? 
// Or just let them add routes asynchronously.
// For simplicity, we call this immediately but routes might appear later.
// Ideally, this should be awaited in main.js.
export { loadPlugins };
export default router;
