import { createApp } from 'vue';
import { createPinia } from 'pinia';
import App from './App.vue';
import router, { loadPlugins } from './router';

const app = createApp(App);

app.use(createPinia());

// Load plugins then mount
loadPlugins().then(() => {
    app.use(router);
    app.mount('#app');
});
