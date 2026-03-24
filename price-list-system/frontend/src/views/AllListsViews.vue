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
        <a href="#" class="nav-item active">
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
            <polyline points="14 2 14 8 20 8"></polyline>
            <line x1="16" y1="13" x2="8" y2="13"></line>
            <line x1="16" y1="17" x2="8" y2="17"></line>
            <polyline points="10 9 9 9 8 9"></polyline>
          </svg>
          Todas las listas
        </a>
        <a href="#" class="nav-item">
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline>
          </svg>
          Actividad
        </a>
       <router-link to="/settings" class="nav-item">
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <circle cx="12" cy="12" r="3"></circle>
            <path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z"></path>
          </svg>
          Configuración
        </router-link>
      </nav>

      <div class="sidebar-footer">
        <div class="user-info" v-if="userEmail">
          <div class="user-avatar">
            {{ userEmail.charAt(0).toUpperCase() }}
          </div>
          <div class="user-details">
            <span class="user-email">{{ userEmail }}</span>
            <span class="user-role">Administrador</span>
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
          <span class="header-badge">Catalogo</span>
          <h1 class="header-title">Todas las Listas</h1>
          <p class="header-subtitle">
            Visualiza todas las listas disponibles y genera directamente desde aqui.
          </p>
        </div>

        <div class="header-stats">
          <div class="stat-card">
            <span class="stat-value">{{ lists.length }}</span>
            <span class="stat-label">Total de Listas</span>
          </div>
          <div class="stat-card">
            <span class="stat-value">{{ totalSizes }}</span>
            <span class="stat-label">Tamanos de Orden</span>
          </div>
        </div>
      </header>

      <!-- Status Messages -->
      <div v-if="statusMessage" class="status-message info">
        <svg class="status-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <circle cx="12" cy="12" r="10"></circle>
          <line x1="12" y1="16" x2="12" y2="12"></line>
          <line x1="12" y1="8" x2="12.01" y2="8"></line>
        </svg>
        <span>{{ statusMessage }}</span>
      </div>

      <div v-if="errorMessage" class="status-message error">
        <svg class="status-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <circle cx="12" cy="12" r="10"></circle>
          <line x1="15" y1="9" x2="9" y2="15"></line>
          <line x1="9" y1="9" x2="15" y2="15"></line>
        </svg>
        <span>{{ errorMessage }}</span>
      </div>

      <!-- Result Panel -->
      <div v-if="result" class="result-banner">
        <div class="result-banner-icon">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path>
            <polyline points="22 4 12 14.01 9 11.01"></polyline>
          </svg>
        </div>
        <div class="result-banner-content">
          <div class="result-banner-row">
            <span class="result-banner-label">Lista:</span>
            <span class="result-banner-value">{{ result.list_name }}</span>
          </div>
          <div class="result-banner-row" v-if="result.order_size_label">
            <span class="result-banner-label">Tamano:</span>
            <span class="result-banner-value">{{ result.order_size_label }}</span>
          </div>
          <div class="result-banner-row">
            <span class="result-banner-label">Archivo:</span>
            <span class="result-banner-value">{{ result.file_name }}</span>
          </div>
        </div>
        <a 
          v-if="result.sharepoint_url" 
          :href="result.sharepoint_url" 
          target="_blank" 
          rel="noopener noreferrer" 
          class="result-banner-link"
        >
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path>
            <polyline points="15 3 21 3 21 9"></polyline>
            <line x1="10" y1="14" x2="21" y2="3"></line>
          </svg>
          Abrir archivo
        </a>
        <button class="result-banner-close" @click="result = null">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <line x1="18" y1="6" x2="6" y2="18"></line>
            <line x1="6" y1="6" x2="18" y2="18"></line>
          </svg>
        </button>
      </div>

      <!-- Loading State -->
      <div v-if="loadingLists" class="loading-state">
        <div class="loading-spinner">
          <svg viewBox="0 0 24 24">
            <circle class="spinner-circle" cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="3"></circle>
          </svg>
        </div>
        <p class="loading-text">Cargando listas...</p>
      </div>

      <!-- Lists Grid -->
      <div v-else class="lists-grid">
        <div v-for="list in lists" :key="list.name" class="list-card">
          <div class="list-card-header">
            <div class="list-icon">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                <polyline points="14 2 14 8 20 8"></polyline>
                <line x1="16" y1="13" x2="8" y2="13"></line>
                <line x1="16" y1="17" x2="8" y2="17"></line>
              </svg>
            </div>
            <div class="list-info">
              <h3 class="list-name">{{ list.name }}</h3>
              <span class="list-code">{{ list.code }}</span>
            </div>
          </div>

          <p class="list-file-name">{{ list.file_name }}</p>

          <div class="sizes-section">
            <p class="sizes-title">Tamanos de orden</p>

            <div v-if="list.order_sizes?.length" class="sizes-list">
              <button
                v-for="size in list.order_sizes"
                :key="size.code"
                class="size-chip"
                :disabled="isProcessing"
                @click="handleGenerateFromCard(list, size)"
              >
                <svg v-if="processingKey === `${list.name}-${size.code}`" class="chip-spinner" viewBox="0 0 24 24">
                  <circle class="spinner-circle" cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="3"></circle>
                </svg>
                <span v-else>{{ size.label }}</span>
              </button>
            </div>

            <div v-else class="empty-sizes">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
                <circle cx="12" cy="12" r="10"></circle>
                <line x1="12" y1="8" x2="12" y2="12"></line>
                <line x1="12" y1="16" x2="12.01" y2="16"></line>
              </svg>
              <span>No hay tamanos configurados</span>
            </div>
          </div>
        </div>
      </div>

      <!-- Empty State -->
      <div v-if="!loadingLists && lists.length === 0 && !errorMessage" class="empty-state">
        <div class="empty-icon">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
            <path d="M13 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"></path>
            <polyline points="13 2 13 9 20 9"></polyline>
          </svg>
        </div>
        <p class="empty-text">No hay listas disponibles</p>
        <p class="empty-hint">Las listas apareceran aqui cuando esten configuradas.</p>
      </div>
    </main>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { fetchLists, generateList } from '../services/apiService'
import { logoutUser, getCurrentUser } from '../services/authService'

const router = useRouter()

const lists = ref([])
const loadingLists = ref(false)
const isProcessing = ref(false)
const processingKey = ref('')
const errorMessage = ref('')
const statusMessage = ref('')
const result = ref(null)
const userEmail = ref('')

const totalSizes = computed(() => {
  return lists.value.reduce((acc, list) => acc + (list.order_sizes?.length || 0), 0)
})

const goToLogin = async () => {
  try {
    await logoutUser()
    router.push('/login')
  } catch (error) {
    errorMessage.value = 'Error al cerrar sesion.'
  }
}

const loadLists = async () => {
  loadingLists.value = true
  errorMessage.value = ''

  try {
    const data = await fetchLists()
    lists.value = data.lists || []
  } catch (error) {
    errorMessage.value = error.message || 'No se pudieron cargar las listas'
  } finally {
    loadingLists.value = false
  }
}

const handleGenerateFromCard = async (list, size) => {
  result.value = null
  errorMessage.value = ''
  isProcessing.value = true
  processingKey.value = `${list.name}-${size.code}`
  statusMessage.value = `Generando ${list.name} - ${size.label}...`

  try {
    const data = await generateList(list.name, size.code)
    result.value = data
    statusMessage.value = data.message || 'Lista generada correctamente.'
  } catch (error) {
    errorMessage.value = error.message || 'No se pudo generar la lista'
    statusMessage.value = ''
  } finally {
    isProcessing.value = false
    processingKey.value = ''
  }
}

onMounted(() => {
  const user = getCurrentUser()
  userEmail.value = user?.email || ''
  loadLists()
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
  --info-blue: #3B82F6;
  --info-blue-light: #DBEAFE;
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
  margin-bottom: 1.5rem;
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
  font-size: 0.9375rem;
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
  font-size: 1.5rem;
  font-weight: 700;
  color: #DC2626;
}

.stat-label {
  display: block;
  font-size: 0.75rem;
  color: var(--gray-500);
  margin-top: 0.25rem;
}

/* Status Messages */
.status-message {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 1rem 1.25rem;
  margin-bottom: 1.5rem;
  border-radius: 12px;
  font-size: 0.875rem;
}

.status-message.info {
  background: #DBEAFE;
  border: 1px solid #BFDBFE;
  color: #1D4ED8;
}

.status-message.error {
  background: #FEE2E2;
  border: 1px solid #FECACA;
  color: #991B1B;
}

.status-icon {
  width: 20px;
  height: 20px;
  flex-shrink: 0;
}

/* Result Banner */
.result-banner {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1rem 1.25rem;
  margin-bottom: 1.5rem;
  background: #D1FAE5;
  border: 1px solid #A7F3D0;
  border-radius: 12px;
}

.result-banner-icon {
  width: 40px;
  height: 40px;
  background: #10B981;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.result-banner-icon svg {
  width: 20px;
  height: 20px;
  color: var(--white);
}

.result-banner-content {
  flex: 1;
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem 1.5rem;
}

.result-banner-row {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.result-banner-label {
  font-size: 0.8125rem;
  color: #065F46;
}

.result-banner-value {
  font-size: 0.875rem;
  font-weight: 600;
  color: #064E3B;
}

.result-banner-link {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.5rem 1rem;
  font-size: 0.8125rem;
  font-weight: 600;
  color: #065F46;
  background: #A7F3D0;
  border-radius: 8px;
  text-decoration: none;
  transition: all 0.15s ease;
}

.result-banner-link:hover {
  background: #6EE7B7;
}

.result-banner-link svg {
  width: 16px;
  height: 16px;
}

.result-banner-close {
  width: 32px;
  height: 32px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: transparent;
  border: none;
  border-radius: 8px;
  color: #065F46;
  cursor: pointer;
  transition: all 0.15s ease;
}

.result-banner-close:hover {
  background: #A7F3D0;
}

.result-banner-close svg {
  width: 18px;
  height: 18px;
}

/* Loading State */
.loading-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 4rem;
  background: var(--white);
  border-radius: 16px;
  border: 1px solid var(--gray-200);
}

.loading-spinner {
  width: 48px;
  height: 48px;
  margin-bottom: 1rem;
}

.loading-spinner svg {
  width: 100%;
  height: 100%;
  animation: spin 1s linear infinite;
  color: #DC2626;
}

.spinner-circle {
  stroke-dasharray: 50;
  stroke-dashoffset: 20;
}

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

.loading-text {
  font-size: 0.9375rem;
  color: var(--gray-500);
}

/* Lists Grid */
.lists-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1.5rem;
}

/* List Card */
.list-card {
  background: var(--white);
  border: 1px solid var(--gray-200);
  border-radius: 16px;
  padding: 1.5rem;
  transition: all 0.2s ease;
}

.list-card:hover {
  border-color: var(--gray-300);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
}

.list-card-header {
  display: flex;
  align-items: flex-start;
  gap: 1rem;
  margin-bottom: 0.75rem;
}

.list-icon {
  width: 44px;
  height: 44px;
  background: #FEE2E2;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.list-icon svg {
  width: 22px;
  height: 22px;
  color: #DC2626;
}

.list-info {
  flex: 1;
  min-width: 0;
}

.list-name {
  font-size: 1rem;
  font-weight: 600;
  color: var(--gray-900);
  margin-bottom: 0.25rem;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.list-code {
  display: inline-block;
  font-size: 0.6875rem;
  font-weight: 700;
  background: var(--gray-100);
  border: 1px solid var(--gray-200);
  color: var(--gray-600);
  padding: 0.25rem 0.5rem;
  border-radius: 6px;
  text-transform: uppercase;
  letter-spacing: 0.025em;
}

.list-file-name {
  font-size: 0.8125rem;
  color: var(--gray-500);
  margin-bottom: 1rem;
  padding-left: 3.5rem;
}

.sizes-section {
  padding-top: 1rem;
  border-top: 1px solid var(--gray-100);
}

.sizes-title {
  font-size: 0.75rem;
  font-weight: 600;
  color: var(--gray-700);
  margin-bottom: 0.75rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.sizes-list {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
}

.size-chip {
  display: flex;
  align-items: center;
  justify-content: center;
  min-width: 80px;
  padding: 0.625rem 1rem;
  font-size: 0.8125rem;
  font-weight: 600;
  color: #DC2626;
  background: #FEE2E2;
  border: 1px solid #FECACA;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.15s ease;
}

.size-chip:hover:not(:disabled) {
  background: #DC2626;
  color: var(--white);
  border-color: #DC2626;
}

.size-chip:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.chip-spinner {
  width: 18px;
  height: 18px;
  animation: spin 1s linear infinite;
}

.empty-sizes {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.75rem 1rem;
  background: var(--gray-50);
  border-radius: 8px;
  font-size: 0.8125rem;
  color: var(--gray-500);
}

.empty-sizes svg {
  width: 16px;
  height: 16px;
  flex-shrink: 0;
}

/* Empty State */
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 4rem;
  background: var(--white);
  border-radius: 16px;
  border: 1px solid var(--gray-200);
}

.empty-icon {
  width: 64px;
  height: 64px;
  background: var(--gray-100);
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 1.25rem;
}

.empty-icon svg {
  width: 32px;
  height: 32px;
  color: var(--gray-400);
}

.empty-text {
  font-size: 1rem;
  font-weight: 600;
  color: var(--gray-700);
  margin-bottom: 0.5rem;
}

.empty-hint {
  font-size: 0.875rem;
  color: var(--gray-500);
}

/* Responsive */
@media (max-width: 1200px) {
  .lists-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 900px) {
  .sidebar {
    display: none;
  }

  .main-content {
    margin-left: 0;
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
</style>
