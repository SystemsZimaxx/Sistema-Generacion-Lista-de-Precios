<template>
  <div class="dashboard-page">
    <!-- Sidebar -->
    <aside class="sidebar">
      <div class="sidebar-header">
        <div class="sidebar-logo">
          <span class="logo-text">FCB</span>
        </div>
        <span class="sidebar-title">Listas de Precios</span>
      </div>

      <nav class="sidebar-nav">
        <router-link to="/dashboard" class="nav-item">
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <rect x="3" y="3" width="7" height="7"></rect>
            <rect x="14" y="3" width="7" height="7"></rect>
            <rect x="14" y="14" width="7" height="7"></rect>
            <rect x="3" y="14" width="7" height="7"></rect>
          </svg>
          Panel Principal
        </router-link>
        <router-link to="/lists-view" class="nav-item">
           <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
            <polyline points="14 2 14 8 20 8"></polyline>
            <line x1="16" y1="13" x2="8" y2="13"></line>
            <line x1="16" y1="17" x2="8" y2="17"></line>
            <polyline points="10 9 9 9 8 9"></polyline>
          </svg>
          Todas las listas
        </router-link>
        <a href="#" class="nav-item">
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline>
          </svg>
          Actividad
        </a>
        <a href="/settings" class="nav-item active">
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <circle cx="12" cy="12" r="3"></circle>
            <path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z"></path>
          </svg>
          Configuración
        </a>
      </nav>

      <div class="sidebar-footer">
        <div class="user-info" v-if="currentUser">
          <div class="user-avatar">
            {{ currentUser.email?.charAt(0).toUpperCase() || 'U' }}
          </div>
          <div class="user-details">
            <span class="user-email">{{ currentUser.email }}</span>
            <span class="user-role">{{ currentUser.role === 'admin' ? 'Administrador' : 'Usuario' }}</span>
          </div>
        </div>
        <button class="logout-btn" @click="goToLogin">
          <svg class="logout-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"></path>
            <polyline points="16 17 21 12 16 7"></polyline>
            <line x1="21" y1="12" x2="9" y2="12"></line>
          </svg>
          Cerrar sesion
        </button>
      </div>
    </aside>

    <!-- Main Content -->
    <main class="main-content">
      <!-- Header -->
      <header class="content-header">
        <div class="header-text">
          <span class="header-badge">Administracion</span>
          <h1 class="header-title">Configuracion de Usuarios</h1>
          <p class="header-subtitle">
            Gestiona los usuarios del sistema. Solo administradores tienen acceso a esta seccion.
          </p>
        </div>

        <div class="header-stats">
          <div class="stat-card">
            <span class="stat-value">{{ users.length }}</span>
            <span class="stat-label">Usuarios Registrados</span>
          </div>
          <div class="stat-card">
            <span class="stat-value">{{ adminCount }}</span>
            <span class="stat-label">Administradores</span>
          </div>
        </div>
      </header>

      <!-- Content Grid -->
      <div class="content-grid">
        <!-- Create User Card -->
        <div class="card create-card">
          <div class="card-header">
            <div class="card-icon">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M16 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path>
                <circle cx="8.5" cy="7" r="4"></circle>
                <line x1="20" y1="8" x2="20" y2="14"></line>
                <line x1="23" y1="11" x2="17" y2="11"></line>
              </svg>
            </div>
            <div>
              <h2 class="card-title">Crear Nuevo Usuario</h2>
              <p class="card-subtitle">Agrega un nuevo usuario al sistema con credenciales temporales.</p>
            </div>
          </div>

          <div class="card-body">
            <form class="user-form" @submit.prevent="handleCreateUser">
              <div class="input-group">
                <label for="email" class="input-label">Correo electronico</label>
                <div class="input-wrapper">
                  <svg class="input-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path>
                    <polyline points="22,6 12,13 2,6"></polyline>
                  </svg>
                  <input
                    id="email"
                    v-model="newUser.email"
                    type="email"
                    class="form-input"
                    placeholder="usuario@empresa.com"
                    required
                  />
                </div>
              </div>

              <div class="input-group">
                <label for="password" class="input-label">Contrasena temporal</label>
                <div class="input-wrapper">
                  <svg class="input-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect>
                    <path d="M7 11V7a5 5 0 0 1 10 0v4"></path>
                  </svg>
                  <input
                    id="password"
                    v-model="newUser.password"
                    type="password"
                    class="form-input"
                    placeholder="Contrasena segura"
                    required
                  />
                </div>
              </div>

              <div class="input-group">
                <label for="role" class="input-label">Rol del usuario</label>
                <div class="select-wrapper">
                  <select id="role" v-model="newUser.role" class="form-select">
                    <option value="user">Usuario</option>
                    <option value="admin">Administrador</option>
                  </select>
                  <svg class="select-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <polyline points="6 9 12 15 18 9"></polyline>
                  </svg>
                </div>
              </div>

              <button type="submit" class="primary-btn" :disabled="isCreating">
                <svg v-if="isCreating" class="btn-spinner" viewBox="0 0 24 24">
                  <circle class="spinner-circle" cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="3"></circle>
                </svg>
                <svg v-else class="btn-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <line x1="12" y1="5" x2="12" y2="19"></line>
                  <line x1="5" y1="12" x2="19" y2="12"></line>
                </svg>
                {{ isCreating ? 'Creando...' : 'Crear Usuario' }}
              </button>
            </form>

            <!-- Success Message -->
            <div v-if="message" class="status-message success">
              <svg class="status-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path>
                <polyline points="22 4 12 14.01 9 11.01"></polyline>
              </svg>
              <span>{{ message }}</span>
            </div>

            <!-- Error Message -->
            <div v-if="errorMessage" class="status-message error">
              <svg class="status-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <circle cx="12" cy="12" r="10"></circle>
                <line x1="15" y1="9" x2="9" y2="15"></line>
                <line x1="9" y1="9" x2="15" y2="15"></line>
              </svg>
              <span>{{ errorMessage }}</span>
            </div>
          </div>
        </div>

        <!-- Users List Card -->
        <div class="card users-card">
          <div class="card-header">
            <div class="card-icon success">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path>
                <circle cx="9" cy="7" r="4"></circle>
                <path d="M23 21v-2a4 4 0 0 0-3-3.87"></path>
                <path d="M16 3.13a4 4 0 0 1 0 7.75"></path>
              </svg>
            </div>
            <div>
              <h2 class="card-title">Usuarios Registrados</h2>
              <p class="card-subtitle">Lista de todos los usuarios con acceso al sistema.</p>
            </div>
          </div>

          <div class="card-body">
            <div v-if="isLoadingUsers" class="loading-state">
              <svg class="loading-spinner" viewBox="0 0 24 24">
                <circle class="spinner-circle" cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="3"></circle>
              </svg>
              <span>Cargando usuarios...</span>
            </div>

            <div v-else-if="users.length > 0" class="users-list">
              <div v-for="user in users" :key="user.uid" class="user-item">
                <div class="user-item-info">
                  <div class="user-item-avatar">
                    {{ user.email?.charAt(0).toUpperCase() || 'U' }}
                  </div>
                  <div class="user-item-details">
                    <span class="user-item-email">{{ user.email }}</span>
                    <span class="user-item-uid">ID: {{ user.uid }}</span>
                  </div>
                </div>

                <div class="user-item-actions">
                  <span :class="['role-badge', user.role === 'admin' ? 'admin' : 'user']">
                    {{ user.role === 'admin' ? 'Admin' : 'Usuario' }}
                  </span>
                  <button class="action-btn" @click="handleChangeRole(user)" title="Cambiar rol">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                      <path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"></path>
                      <path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"></path>
                    </svg>
                  </button>
                 <button
                    class="secondary-btn"
                    :disabled="user.uid === currentUser?.uid"
                    @click="openDeleteModal(user)"
                  >
                    Eliminar
                  </button>
                </div>
              </div>
            </div>

            <div v-else class="empty-state">
              <div class="empty-icon">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
                  <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path>
                  <circle cx="9" cy="7" r="4"></circle>
                  <path d="M23 21v-2a4 4 0 0 0-3-3.87"></path>
                  <path d="M16 3.13a4 4 0 0 1 0 7.75"></path>
                </svg>
              </div>
              <p class="empty-text">No hay usuarios registrados.</p>
              <p class="empty-hint">Crea el primer usuario usando el formulario.</p>
            </div>
          </div>
        </div>
      </div>

        <div v-if="showDeleteModal" class="modal-overlay">
    <div class="modal-card">
      <h3 class="modal-title">Confirmar eliminación</h3>
      <p class="modal-text">
        ¿Estás seguro de que deseas eliminar a este usuario?
      </p>
      <p class="modal-user" v-if="userToDelete">
        {{ userToDelete.email }}
      </p>

      <div class="modal-actions">
        <button class="secondary-btn" @click="closeDeleteModal">
          Cancelar
        </button>
        <button class="danger-btn" @click="handleDeleteUser">
          Eliminar
        </button>
      </div>
    </div>
  </div>
    </main>
  </div>
</template>

<script setup>
import { onMounted, ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import {
  fetchAdminUsers,
  createAdminUser,
  deleteAdminUser,
  updateAdminUserRole,
  fetchCurrentUser,
} from '../services/apiService'
import { logoutUser, getCurrentUser } from '../services/authService'

const router = useRouter()

const users = ref([])
const message = ref('')
const errorMessage = ref('')
const isCreating = ref(false)
const isLoadingUsers = ref(false)
const currentUser = ref(null)
const showDeleteModal = ref(false)
const userToDelete = ref(null)

const newUser = ref({
  email: '',
  password: '',
  role: 'user',
})

const adminCount = computed(() => {
  return users.value.filter(u => u.role === 'admin').length
})

const goToLogin = async () => {
  try {
    await logoutUser()
    router.push('/login')
  } catch (error) {
    errorMessage.value = 'Error al cerrar sesion.'
  }
}

const loadUsers = async () => {
  isLoadingUsers.value = true
  errorMessage.value = ''
  try {
    const data = await fetchAdminUsers()
    users.value = data.users || []
  } catch (error) {
    errorMessage.value = error.message || 'No se pudieron cargar los usuarios'
  } finally {
    isLoadingUsers.value = false
  }
}

const handleCreateUser = async () => {
  message.value = ''
  errorMessage.value = ''
  isCreating.value = true

  try {
    await createAdminUser(newUser.value)
    message.value = 'Usuario creado correctamente'
    newUser.value = { email: '', password: '', role: 'user' }
    await loadUsers()
  } catch (error) {
    errorMessage.value = error.message || 'No se pudo crear el usuario'
  } finally {
    isCreating.value = false
  }
}

const handleDeleteUser = async () => {
  if (!userToDelete.value) return

  message.value = ''
  errorMessage.value = ''

  try {
    await deleteAdminUser(userToDelete.value.uid)
    message.value = 'Usuario eliminado correctamente'
    closeDeleteModal()
    await loadUsers()
  } catch (error) {
    errorMessage.value = error.message || 'No se pudo eliminar el usuario'
  }
}

const handleChangeRole = async (user) => {
  message.value = ''
  errorMessage.value = ''

  const nextRole = user.role === 'admin' ? 'user' : 'admin'

  try {
    await updateAdminUserRole(user.uid, nextRole)
    message.value = 'Rol actualizado correctamente'
    await loadUsers()
  } catch (error) {
    errorMessage.value = error.message || 'No se pudo actualizar el rol'
  }
}

const openDeleteModal = (user) => {
  userToDelete.value = user
  showDeleteModal.value = true
}

const closeDeleteModal = () => {
  showDeleteModal.value = false
  userToDelete.value = null
}

onMounted(async () => {
  const user = getCurrentUser()
  
  try {
    const me = await fetchCurrentUser()
    currentUser.value = me
  } catch (error) {
    currentUser.value = user
  }

  loadUsers()
})
</script>

<style scoped>
/* CSS Variables - Red & White Theme */
:root {
  --primary-red: #DC2626;
  --primary-red-dark: #B91C1C;
  --primary-red-light: #FEE2E2;
  --white: #FFFFFF;
  --gray-50: #F9FAFB;
  --gray-100: #F3F4F6;
  --gray-200: #E5E7EB;
  --gray-300: #D1D5DB;
  --gray-400: #9CA3AF;
  --gray-500: #6B7280;
  --gray-600: #4B5563;
  --gray-700: #374151;
  --gray-800: #1F2937;
  --gray-900: #111827;
  --success-green: #10B981;
  --success-green-light: #D1FAE5;
  --error-red: #EF4444;
  --error-red-light: #FEE2E2;
}

.dashboard-page {
  min-height: 100vh;
  display: flex;
  background: var(--gray-50);
}

/* Sidebar */
.sidebar {
  width: 280px;
  background: var(--white);
  border-right: 1px solid var(--gray-200);
  display: flex;
  flex-direction: column;
  position: fixed;
  top: 0;
  left: 0;
  bottom: 0;
  z-index: 50;
}

.sidebar-header {
  padding: 1.5rem;
  display: flex;
  align-items: center;
  gap: 0.75rem;
  border-bottom: 1px solid var(--gray-100);
}

.sidebar-logo {
  width: 40px;
  height: 40px;
  background: linear-gradient(135deg, #DC2626 0%, #B91C1C 100%);
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.logo-text {
  font-size: 0.875rem;
  font-weight: 800;
  color: var(--white);
  letter-spacing: -0.025em;
}

.sidebar-title {
  font-size: 1.125rem;
  font-weight: 700;
  color: var(--gray-900);
  letter-spacing: -0.025em;
}

/* Navigation */
.sidebar-nav {
  flex: 1;
  padding: 1rem;
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 0.75rem 1rem;
  border-radius: 10px;
  font-size: 0.9375rem;
  font-weight: 500;
  color: var(--gray-600);
  text-decoration: none;
  transition: all 0.15s ease;
}

.nav-item:hover {
  background: var(--gray-100);
  color: var(--gray-900);
}

.nav-item.active {
  background: #FEE2E2;
  color: #DC2626;
}

.nav-icon {
  width: 20px;
  height: 20px;
  flex-shrink: 0;
}

/* Sidebar Footer */
.sidebar-footer {
  padding: 1rem;
  border-top: 1px solid var(--gray-100);
}

.user-info {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 0.75rem;
  margin-bottom: 0.75rem;
  background: var(--gray-50);
  border-radius: 10px;
}

.user-avatar {
  width: 36px;
  height: 36px;
  background: linear-gradient(135deg, #DC2626 0%, #B91C1C 100%);
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.875rem;
  font-weight: 600;
  color: var(--white);
}

.user-details {
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.user-email {
  font-size: 0.8125rem;
  font-weight: 500;
  color: var(--gray-900);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.user-role {
  font-size: 0.75rem;
  color: var(--gray-500);
}

.logout-btn {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  padding: 0.75rem 1rem;
  font-size: 0.875rem;
  font-weight: 500;
  color: var(--gray-600);
  background: transparent;
  border: 1px solid var(--gray-200);
  border-radius: 10px;
  cursor: pointer;
  transition: all 0.15s ease;
}

.logout-btn:hover {
  background: #FEE2E2;
  border-color: #FECACA;
  color: #DC2626;
}

.logout-icon {
  width: 18px;
  height: 18px;
}

/* Main Content */
.main-content {
  flex: 1;
  margin-left: 280px;
  padding: 2rem;
  min-height: 100vh;
}

/* Header */
.content-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 2rem;
  padding: 2rem;
  background: var(--white);
  border-radius: 16px;
  border: 1px solid var(--gray-200);
}

.header-badge {
  display: inline-block;
  padding: 0.25rem 0.75rem;
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: #DC2626;
  background: #FEE2E2;
  border-radius: 9999px;
  margin-bottom: 0.75rem;
}

.header-title {
  font-size: 1.75rem;
  font-weight: 700;
  color: var(--gray-900);
  margin-bottom: 0.5rem;
  letter-spacing: -0.025em;
}

.header-subtitle {
  font-size: 1rem;
  color: var(--gray-500);
  max-width: 400px;
  line-height: 1.5;
}

.header-stats {
  display: flex;
  gap: 1rem;
}

.stat-card {
  padding: 1rem 1.5rem;
  background: var(--gray-50);
  border-radius: 12px;
  text-align: center;
  min-width: 120px;
}

.stat-value {
  display: block;
  font-size: 1.75rem;
  font-weight: 700;
  color: #DC2626;
  line-height: 1;
  margin-bottom: 0.25rem;
}

.stat-label {
  font-size: 0.75rem;
  color: var(--gray-500);
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

/* Content Grid */
.content-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1.5rem;
}

@media (max-width: 1200px) {
  .content-grid {
    grid-template-columns: 1fr;
  }
}

/* Cards */
.card {
  background: var(--white);
  border-radius: 16px;
  border: 1px solid var(--gray-200);
  overflow: hidden;
}

.card-header {
  display: flex;
  align-items: flex-start;
  gap: 1rem;
  padding: 1.5rem;
  border-bottom: 1px solid var(--gray-100);
}

.card-icon {
  width: 48px;
  height: 48px;
  background: #FEE2E2;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.card-icon svg {
  width: 24px;
  height: 24px;
  color: #DC2626;
}

.card-icon.success {
  background: #D1FAE5;
}

.card-icon.success svg {
  color: #10B981;
}

.card-title {
  font-size: 1.125rem;
  font-weight: 600;
  color: var(--gray-900);
  margin-bottom: 0.25rem;
}

.card-subtitle {
  font-size: 0.875rem;
  color: var(--gray-500);
}

.card-body {
  padding: 1.5rem;
}

/* Form Styles */
.user-form {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.input-group {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.input-label {
  font-size: 0.875rem;
  font-weight: 500;
  color: var(--gray-700);
}

.input-wrapper {
  position: relative;
  display: flex;
  align-items: center;
}

.input-icon {
  position: absolute;
  left: 1rem;
  width: 20px;
  height: 20px;
  color: var(--gray-400);
  pointer-events: none;
}

.form-input {
  width: 100%;
  padding: 0.875rem 1rem 0.875rem 3rem;
  font-size: 0.9375rem;
  color: var(--gray-900);
  background: var(--white);
  border: 1px solid var(--gray-200);
  border-radius: 10px;
  outline: none;
  transition: all 0.15s ease;
}

.form-input:focus {
  border-color: #DC2626;
  box-shadow: 0 0 0 3px rgba(220, 38, 38, 0.1);
}

.form-input::placeholder {
  color: var(--gray-400);
}

.select-wrapper {
  position: relative;
}

.form-select {
  width: 100%;
  padding: 0.875rem 3rem 0.875rem 1rem;
  font-size: 0.9375rem;
  color: var(--gray-900);
  background: var(--white);
  border: 1px solid var(--gray-200);
  border-radius: 10px;
  outline: none;
  appearance: none;
  cursor: pointer;
  transition: all 0.15s ease;
}

.form-select:focus {
  border-color: #DC2626;
  box-shadow: 0 0 0 3px rgba(220, 38, 38, 0.1);
}

.select-arrow {
  position: absolute;
  right: 1rem;
  top: 50%;
  transform: translateY(-50%);
  width: 20px;
  height: 20px;
  color: var(--gray-400);
  pointer-events: none;
}

/* Buttons */
.primary-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  padding: 0.875rem 1.5rem;
  font-size: 0.9375rem;
  font-weight: 600;
  color: var(--white);
  background: linear-gradient(135deg, #DC2626 0%, #B91C1C 100%);
  border: none;
  border-radius: 10px;
  cursor: pointer;
  transition: all 0.15s ease;
  margin-top: 0.5rem;
}

.primary-btn:hover:not(:disabled) {
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(220, 38, 38, 0.35);
}

.primary-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.btn-icon {
  width: 18px;
  height: 18px;
}

.btn-spinner {
  width: 20px;
  height: 20px;
  animation: spin 1s linear infinite;
}

.spinner-circle {
  stroke-dasharray: 60;
  stroke-dashoffset: 45;
  stroke-linecap: round;
}

@keyframes spin {
  100% { transform: rotate(360deg); }
}

/* Status Messages */
.status-message {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 1rem;
  border-radius: 10px;
  font-size: 0.875rem;
  margin-top: 1rem;
}

.status-message.success {
  background: #D1FAE5;
  color: #065F46;
}

.status-message.error {
  background: #FEE2E2;
  color: #991B1B;
}

.status-icon {
  width: 20px;
  height: 20px;
  flex-shrink: 0;
}

/* Users List */
.users-list {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.user-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 1rem;
  background: var(--gray-50);
  border-radius: 10px;
  transition: all 0.15s ease;
}

.user-item:hover {
  background: var(--gray-100);
}

.user-item-info {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.user-item-avatar {
  width: 40px;
  height: 40px;
  background: linear-gradient(135deg, #DC2626 0%, #B91C1C 100%);
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1rem;
  font-weight: 600;
  color: var(--white);
}

.user-item-details {
  display: flex;
  flex-direction: column;
}

.user-item-email {
  font-size: 0.9375rem;
  font-weight: 500;
  color: var(--gray-900);
}

.user-item-uid {
  font-size: 0.75rem;
  color: var(--gray-500);
  font-family: monospace;
}

.user-item-actions {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.role-badge {
  padding: 0.25rem 0.75rem;
  font-size: 0.75rem;
  font-weight: 600;
  border-radius: 9999px;
}

.role-badge.admin {
  background: #FEE2E2;
  color: #DC2626;
}

.role-badge.user {
  background: var(--gray-200);
  color: var(--gray-600);
}

.action-btn {
  width: 36px;
  height: 36px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--white);
  border: 1px solid var(--gray-200);
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.15s ease;
}

.action-btn svg {
  width: 16px;
  height: 16px;
  color: var(--gray-500);
}

.action-btn:hover {
  background: var(--gray-100);
  border-color: var(--gray-300);
}

.action-btn:hover svg {
  color: var(--gray-700);
}

.action-btn.danger:hover {
  background: #FEE2E2;
  border-color: #FECACA;
}

.action-btn.danger:hover svg {
  color: #DC2626;
}

/* Loading State */
.loading-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 3rem;
  gap: 1rem;
  color: var(--gray-500);
}

.loading-spinner {
  width: 32px;
  height: 32px;
  animation: spin 1s linear infinite;
  color: #DC2626;
}

/* Empty State */
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 3rem;
  text-align: center;
}

.empty-icon {
  width: 64px;
  height: 64px;
  background: var(--gray-100);
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 1rem;
}

.empty-icon svg {
  width: 32px;
  height: 32px;
  color: var(--gray-400);
}

.empty-text {
  font-size: 1rem;
  font-weight: 500;
  color: var(--gray-700);
  margin-bottom: 0.25rem;
}

.empty-hint {
  font-size: 0.875rem;
  color: var(--gray-500);
}

/* Responsive */
@media (max-width: 768px) {
  .sidebar {
    display: none;
  }

  .main-content {
    margin-left: 0;
    padding: 1rem;
  }

  .content-header {
    flex-direction: column;
    gap: 1.5rem;
  }

  .header-stats {
    width: 100%;
  }

  .stat-card {
    flex: 1;
  }
}

.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(15, 23, 42, 0.45);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 24px;
  z-index: 1000;
}

.modal-card {
  width: 100%;
  max-width: 460px;
  background: #ffffff;
  border-radius: 18px;
  padding: 24px;
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.18);
  border: 1px solid #e5e7eb;
}

.modal-title {
  margin: 0 0 12px 0;
  font-size: 22px;
  font-weight: 700;
  color: #111827;
}

.modal-text {
  margin: 0 0 10px 0;
  color: #4b5563;
  line-height: 1.6;
}

.modal-user {
  margin: 0 0 20px 0;
  font-weight: 700;
  color: #b91c1c;
  word-break: break-word;
}

.modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
}

.danger-btn {
  border: none;
  border-radius: 12px;
  padding: 12px 18px;
  font-size: 14px;
  font-weight: 700;
  cursor: pointer;
  background: #dc2626;
  color: white;
}

.danger-btn:hover {
  background: #b91c1c;
}
</style>
