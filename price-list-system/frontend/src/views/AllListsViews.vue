<template>
  <div class="dashboard-page">
    <!-- Sidebar Overlay -->
    <div class="sidebar-overlay" :class="{ show: isSidebarOpen }" @click="isSidebarOpen = false"></div>

    <!-- Sidebar -->
    <aside class="sidebar" :class="{ open: isSidebarOpen }">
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
        <router-link v-if="currentUser && currentUser.role === 'admin'" to="/settings" class="nav-item">
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <circle cx="12" cy="12" r="3"></circle>
            <path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z"></path>
          </svg>
          Configuracion
        </router-link>
      </nav>

      <div class="sidebar-footer">
        <div class="user-info" v-if="userEmail && currentUser">
          <div class="user-avatar">
            {{ userEmail.charAt(0).toUpperCase() }}
          </div>
          <div class="user-details">
            <span class="user-email">{{ userEmail }}</span>
            <span class="user-role">{{ currentUser?.role || '' }}</span>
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
      <!-- Mobile Top Bar -->
      <div class="mobile-top-bar">
        <div class="logo-container">
          <div class="logo-icon-small">FCB</div>
          <span class="logo-text-small">Sistema Admin</span>
        </div>
        <button class="mobile-menu-btn" @click="isSidebarOpen = true">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <line x1="3" y1="12" x2="21" y2="12"></line>
            <line x1="3" y1="6" x2="21" y2="6"></line>
            <line x1="3" y1="18" x2="21" y2="18"></line>
          </svg>
        </button>
      </div>

      <!-- Header -->
      <header class="content-header">
        <div class="header-text">
          <span class="header-badge">
            <svg class="badge-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"></path>
              <path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"></path>
            </svg>
            Catalogo
          </span>
          <h1 class="header-title">Todas las Listas</h1>
          <p class="header-subtitle">
            Visualiza todas las listas disponibles y genera directamente desde aqui.
          </p>
        </div>

        <div class="header-stats">
          <div class="stat-card">
            <div class="stat-icon">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                <polyline points="14 2 14 8 20 8"></polyline>
              </svg>
            </div>
            <div class="stat-content">
              <span class="stat-value">{{ lists.length }}</span>
              <span class="stat-label">Total de Listas</span>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon success">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                <line x1="3" y1="9" x2="21" y2="9"></line>
                <line x1="9" y1="21" x2="9" y2="9"></line>
              </svg>
            </div>
            <div class="stat-content">
              <span class="stat-value">{{ totalSizes }}</span>
              <span class="stat-label">Tamanos de Orden</span>
            </div>
          </div>
        </div>
      </header>

      <!-- Status Messages -->
      <Transition name="fade-slide">
        <div v-if="statusMessage" class="status-message info">
          <svg class="status-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <circle cx="12" cy="12" r="10"></circle>
            <line x1="12" y1="16" x2="12" y2="12"></line>
            <line x1="12" y1="8" x2="12.01" y2="8"></line>
          </svg>
          <span>{{ statusMessage }}</span>
        </div>
      </Transition>

      <Transition name="fade-slide">
        <div v-if="errorMessage" class="status-message error">
          <svg class="status-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <circle cx="12" cy="12" r="10"></circle>
            <line x1="15" y1="9" x2="9" y2="15"></line>
            <line x1="9" y1="9" x2="15" y2="15"></line>
          </svg>
          <span>{{ errorMessage }}</span>
        </div>
      </Transition>

      <!-- Result Panel -->
      <Transition name="slide-down">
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
          <button
            v-if="result?.sharepoint_url && result?.file_name"
            type="button"
            class="result-banner-link"
            @click="downloadFile(result.file_name)"
          >
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path>
              <polyline points="15 3 21 3 21 9"></polyline>
              <line x1="10" y1="14" x2="21" y2="3"></line>
            </svg>
            Abrir archivo
          </button>
          <button class="result-banner-close" @click="result = null">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <line x1="18" y1="6" x2="6" y2="18"></line>
              <line x1="6" y1="6" x2="18" y2="18"></line>
            </svg>
          </button>
        </div>
      </Transition>

      <!-- Loading State -->
      <Transition name="fade" mode="out-in">
        <div v-if="loadingLists" class="loading-state" key="loading">
          <div class="loading-spinner">
            <svg viewBox="0 0 24 24">
              <circle class="spinner-circle" cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="3"></circle>
            </svg>
          </div>
          <p class="loading-text">Cargando listas...</p>
        </div>

        <!-- Lists Grid -->
        <div v-else-if="lists.length > 0" class="lists-grid" key="lists">
          <TransitionGroup name="card-list">
            <div v-for="(list, index) in lists" :key="list.name" class="list-card" :style="{ '--delay': index * 0.05 + 's' }">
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
                <div class="list-status" :class="{ active: list.active }">
                  <span class="status-dot"></span>
                  {{ list.active ? 'Activa' : 'Inactiva' }}
                </div>
              </div>

              <p class="list-file-name">
                <svg class="file-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M13 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"></path>
                  <polyline points="13 2 13 9 20 9"></polyline>
                </svg>
                {{ list.file_name }}
              </p>

              <div class="sizes-section">
                <p class="sizes-title">
                  <svg class="sizes-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                    <line x1="3" y1="9" x2="21" y2="9"></line>
                    <line x1="9" y1="21" x2="9" y2="9"></line>
                  </svg>
                  Tamanos de orden
                </p>

                <div v-if="list.order_sizes?.length" class="sizes-list">
                  <button
                    v-for="size in list.order_sizes"
                    :key="size.code"
                    class="size-chip"
                    :disabled="isProcessing"
                    :class="{ processing: processingKey === `${list.name}-${size.code}` }"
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
          </TransitionGroup>
        </div>

        <!-- Empty State -->
        <div v-else class="empty-state-card" key="empty">
          <div class="empty-icon">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
              <path d="M13 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"></path>
              <polyline points="13 2 13 9 20 9"></polyline>
            </svg>
          </div>
          <p class="empty-text">No hay listas disponibles</p>
          <p class="empty-hint">Las listas apareceran aqui cuando esten configuradas.</p>
        </div>
      </Transition>
    </main>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { fetchLists, generateList, fetchCurrentUser, downloadGeneratedXlsx } from '../services/apiService'
import { logoutUser, getCurrentUser } from '../services/authService'

const router = useRouter()

const isSidebarOpen = ref(false)

const lists = ref([])
const loadingLists = ref(false)
const isProcessing = ref(false)
const processingKey = ref('')
const errorMessage = ref('')
const statusMessage = ref('')
const result = ref(null)
const userEmail = ref('')
const currentUser = ref(null)
const isAdmin = ref(false)

const downloadFile = async (fileName) => {
  try {
    const blob = await downloadGeneratedXlsx(fileName)
    const url = window.URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = fileName || 'price_list.xlsx'
    document.body.appendChild(a)
    a.click()
    a.remove()
    window.URL.revokeObjectURL(url)
  } catch (e) {
    alert(e?.message || 'No se pudo descargar el archivo')
  }
}

const totalSizes = computed(() => {
  return lists.value.reduce((acc, list) => acc + (list.order_sizes?.length || 0), 0)
})

const loadUserProfile = async () => {
  const me = await fetchCurrentUser()
  currentUser.value = me
  userEmail.value = me.email || ''
  isAdmin.value = me.role === 'admin'
}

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
  loadUserProfile()
})
</script>

<style scoped>
@import '../assets/styles/main.css';

/* AllLists-specific styles */
.badge-icon {
  width: 14px;
  height: 14px;
  margin-right: var(--spacing-1);
}

.header-badge {
  display: inline-flex;
  align-items: center;
}

.stat-card {
  display: flex;
  align-items: center;
  gap: var(--spacing-3);
  padding: var(--spacing-4) var(--spacing-5);
}

.stat-icon {
  width: 44px;
  height: 44px;
  background: var(--fcb-red-light);
  border-radius: var(--radius-lg);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.stat-icon svg {
  width: 22px;
  height: 22px;
  color: var(--fcb-red);
}

.stat-icon.success {
  background: var(--success-light);
}

.stat-icon.success svg {
  color: var(--success);
}

.stat-content {
  display: flex;
  flex-direction: column;
}

/* List card enhancements */
.list-card {
  animation: card-enter 0.4s ease-out backwards;
  animation-delay: var(--delay, 0s);
}

@keyframes card-enter {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.list-card-header {
  display: flex;
  align-items: flex-start;
  gap: var(--spacing-3);
}

.list-status {
  display: inline-flex;
  align-items: center;
  gap: var(--spacing-1);
  padding: var(--spacing-1) var(--spacing-2);
  font-size: var(--font-size-xs);
  font-weight: 600;
  color: var(--gray-500);
  background: var(--gray-100);
  border-radius: var(--radius-full);
  margin-left: auto;
}

.status-dot {
  width: 6px;
  height: 6px;
  background: var(--gray-400);
  border-radius: 50%;
}

.list-status.active {
  color: var(--success-dark);
  background: var(--success-light);
}

.list-status.active .status-dot {
  background: var(--success);
}

.file-icon {
  width: 14px;
  height: 14px;
  margin-right: var(--spacing-1);
  vertical-align: middle;
}

.list-file-name {
  display: flex;
  align-items: center;
}

.sizes-icon {
  width: 14px;
  height: 14px;
  margin-right: var(--spacing-1);
  vertical-align: middle;
}

.sizes-title {
  display: flex;
  align-items: center;
}

.size-chip.processing {
  background: var(--fcb-red);
  color: var(--white);
  border-color: var(--fcb-red);
}

.chip-spinner {
  width: 16px;
  height: 16px;
  animation: spin 1s linear infinite;
}

.spinner-circle {
  stroke-dasharray: 50;
  stroke-dashoffset: 20;
}

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

.empty-state-card {
  background: var(--white);
  border: 1px solid var(--gray-200);
  border-radius: var(--radius-2xl);
  padding: var(--spacing-12);
  text-align: center;
}

/* Transitions */
.fade-slide-enter-active,
.fade-slide-leave-active {
  transition: all 0.3s ease;
}

.fade-slide-enter-from,
.fade-slide-leave-to {
  opacity: 0;
  transform: translateY(-10px);
}

.slide-down-enter-active,
.slide-down-leave-active {
  transition: all 0.4s ease;
}

.slide-down-enter-from,
.slide-down-leave-to {
  opacity: 0;
  transform: translateY(-20px);
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.3s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

.card-list-enter-active {
  transition: all 0.4s ease;
}

.card-list-leave-active {
  transition: all 0.3s ease;
}

.card-list-enter-from {
  opacity: 0;
  transform: scale(0.9);
}

.card-list-leave-to {
  opacity: 0;
  transform: scale(0.9);
}

.card-list-move {
  transition: transform 0.3s ease;
}
</style>
