import BadgeCatalog from './views/BadgeCatalog.vue';
import BadgeDetail from './views/BadgeDetail.vue';

export default {
    routes: [
        {
            path: '/badges',
            name: 'BadgeCatalog',
            component: BadgeCatalog
        },
        {
            path: '/badges/:id',
            name: 'BadgeDetail',
            component: BadgeDetail
        }
    ]
};
