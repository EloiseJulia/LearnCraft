import Assistant from './views/Assistant.vue';
import AdminKnowledgeBase from './views/AdminKnowledgeBase.vue';

export default {
    routes: [
        {
            path: '/ai-assistant',
            name: 'AIAssistant',
            component: Assistant,
            meta: { requiresAuth: true }
        },
        {
            path: '/admin/ai-knowledge',
            name: 'AIKnowledgeBase',
            component: AdminKnowledgeBase,
            meta: { requiresAuth: true, requiresAdmin: true }
        }
    ]
};
