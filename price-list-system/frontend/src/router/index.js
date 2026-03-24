import { createRouter, createWebHistory } from 'vue-router'
import LoginView from '../views/LoginView.vue'
import DashboardView from '../views/DashboardView.vue'
import SettingsView from '../views/SettingsView.vue'
import { getCurrentUser, watchAuthState } from '../services/authService'
import { fetchCurrentUser } from '../services/apiService'
import AllListsViews from '../views/AllListsViews.vue'

const routes = [
  {
    path: '/',
    redirect: '/login',
  },
  {
    path: '/login',
    name: 'login',
    component: LoginView,
    meta: { requiresGuest: true },
  },
  {
    path: '/dashboard',
    name: 'dashboard',
    component: DashboardView,
    meta: { requiresAuth: true },
  },
  {
    path: '/settings',
    name: 'settings',
    component: SettingsView,
    meta: { requiresAuth: true, requiresAdmin: true },
  },
  {
    path: '/lists-view',
    name: 'lists-view',
    component: AllListsViews,
    meta: { requiresAuth: true },
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

function waitForAuthInit() {
  return new Promise((resolve) => {
    const unsubscribe = watchAuthState(() => {
      unsubscribe()
      resolve()
    })
  })
}

router.beforeEach(async (to, from, next) => {
  await waitForAuthInit()

  const user = getCurrentUser()

  if (to.meta.requiresAuth && !user) {
    next('/login')
    return
  }

  if (to.meta.requiresGuest && user) {
    next('/dashboard')
    return
  }

  if (to.meta.requiresAdmin) {
    try {
      const me = await fetchCurrentUser()

      if (me.role !== 'admin') {
        next('/dashboard')
        return
      }
    } catch (error) {
      next('/dashboard')
      return
    }
  }

  next()
})

export default router