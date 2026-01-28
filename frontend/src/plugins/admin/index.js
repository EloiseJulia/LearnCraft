import AdminDashboard from './views/AdminDashboard.vue';

export default {
    routes: [
        {
            path: '/admin',
            name: 'AdminDashboard',
            component: AdminDashboard,
            meta: { requiresAuth: true, requiresAdmin: true } // Need to handle requiresAdmin in router
        }
    ]
};
