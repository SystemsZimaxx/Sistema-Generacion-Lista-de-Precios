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
        <a href="#" class="nav-item active">
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <rect x="3" y="3" width="7" height="7"></rect>
            <rect x="14" y="3" width="7" height="7"></rect>
            <rect x="14" y="14" width="7" height="7"></rect>
            <rect x="3" y="14" width="7" height="7"></rect>
          </svg>
          Panel Principal
        </a>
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
          <span class="header-badge">Herramienta Interna</span>
          <h1 class="header-title">Generador de Listas de Precios</h1>
          <p class="header-subtitle">
            Genera listas de precios en Excel desde Sellercloud y subalas a SharePoint.
          </p>
        </div>

        <div class="header-stats">
          <div class="stat-card">
            <span class="stat-value">{{ lists.length }}</span>
            <span class="stat-label">Listas Disponibles</span>
          </div>
          <div class="stat-card">
            <span class="stat-value">{{ result ? '1' : '0' }}</span>
            <span class="stat-label">Sesion Actual</span>
          </div>
        </div>
      </header>

      <!-- Content Grid -->
      <div class="content-grid">
        <!-- Generate Card -->
        <div class="card generate-card">
          <div class="card-header">
            <div class="card-icon">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <line x1="12" y1="5" x2="12" y2="19"></line>
                <line x1="5" y1="12" x2="19" y2="12"></line>
              </svg>
            </div>
            <div>
              <h2 class="card-title">Generar una Lista</h2>
              <p class="card-subtitle">Selecciona la lista y el tamaño de la orden para iniciar el proceso.</p>
            </div>
          </div>

          <div class="card-body">
            <div class="input-group">
              <label for="list" class="input-label">Seleccionar lista de precios</label>
              <div class="select-wrapper">
                <select
                  id="list"
                  v-model="selectedList"
                  class="form-select"
                  :disabled="loadingLists || isProcessing"
                  @change="handleListChange"
                >
                  <option disabled value="">
                    {{ loadingLists ? 'Cargando listas...' : 'Elige una lista' }}
                  </option>
                  <option v-for="list in lists" :key="list.name" :value="list.name">
                    {{ list.name }}
                  </option>
                </select>
                <svg class="select-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <polyline points="6 9 12 15 18 9"></polyline>
                </svg>
              </div>
            </div>

            <div class="input-group">
              <label for="order-size" class="input-label">Tamaño de la orden</label>
              <div class="select-wrapper">
                <select
                  id="order-size"
                  v-model="selectedOrderSizeCode"
                  class="form-select"
                  :disabled="!selectedList || isProcessing"
                >
                  <option disabled value="">
                    {{ selectedList ? 'Elige un tamaño de orden' : 'Primero selecciona una lista' }}
                  </option>
                  <option
                    v-for="size in availableOrderSizes"
                    :key="size.code"
                    :value="size.code"
                  >
                    {{ size.label }}
                  </option>
                </select>
                <svg class="select-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <polyline points="6 9 12 15 18 9"></polyline>
                </svg>
              </div>
            </div>

            <button
              class="primary-btn"
              :disabled="isProcessing || loadingLists || !selectedList || !selectedOrderSizeCode"
              @click="handleGenerateList"
            >
              <svg v-if="isProcessing" class="btn-spinner" viewBox="0 0 24 24">
                <circle class="spinner-circle" cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="3"></circle>
              </svg>
              <svg v-else class="btn-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <polygon points="5 3 19 12 5 21 5 3"></polygon>
              </svg>
              {{ isProcessing ? 'Procesando...' : 'Generar Lista' }}
            </button>

            <div v-if="statusMessage" class="status-message info">
              <svg class="status-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <circle cx="12" cy="12" r="10"></circle>
                <line x1="12" y1="16" x2="12" y2="12"></line>
                <line x1="12" y1="8" x2="12.01" y2="8"></line>
              </svg>
              <span>{{ statusMessage }}</span>
            </div>

            <div v-if="errorMessage" class="message-box error-box">
              <strong>Error:</strong> {{ errorMessage }}
            </div>
          </div>
        </div>

        <!-- Result Card -->
        <div class="card result-card">
          <div class="card-header">
            <div class="card-icon success">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path>
                <polyline points="22 4 12 14.01 9 11.01"></polyline>
              </svg>
            </div>
            <div>
              <h2 class="card-title">Ultimo Resultado</h2>
              <p class="card-subtitle">Revisa la salida de la ultima solicitud de generacion.</p>
            </div>
          </div>

          <div class="card-body">
                          <div v-if="generationStatus === 'processing'" class="result-panel info-box">
                <div class="result-header">
                  <div>
                    <p class="result-kicker info">Proceso en curso</p>
                    <h3 class="result-title">Generando lista</h3>
                  </div>
                  <span class="status-pill processing">Procesando</span>
                </div>

                <div class="empty-state small-state">
                  Estamos generando el archivo y preparando el resultado.
                </div>
              </div>

              <div v-else-if="generationStatus === 'success' && result" class="result-panel success-box">
                <div class="result-header">
                  <div>
                    <p class="result-kicker success">Último resultado</p>
                    <h3 class="result-title">Generación completada</h3>
                  </div>
                  <span class="status-pill success">Exitoso</span>
                </div>

                <div class="result-grid">
                  <div class="result-card-item">
                    <span class="result-label">Lista seleccionada</span>
                    <span class="result-value">{{ selectedList }}</span>
                  </div>

                  <div class="result-card-item" v-if="result?.order_size_label">
                    <span class="result-label">Tamaño de orden</span>
                    <span class="result-value">{{ result.order_size_label }}</span>
                  </div>

                  <div class="result-card-item" v-if="generationTimestamp">
                    <span class="result-label">Fecha y hora</span>
                    <span class="result-value">{{ generationTimestamp }}</span>
                  </div>

                  <div class="result-card-item">
                    <span class="result-label">Nombre del archivo</span>
                    <span class="result-value">{{ result.file_name }}</span>
                  </div>

                  <div class="result-card-item">
                    <span class="result-label">Fecha y hora</span>
                    <span class="result-value">{{ generationTimestamp }}</span>
                  </div>

                  <div class="result-card-item">
                    <span class="result-label">Estado</span>
                    <span class="result-value">Subido correctamente</span>
                  </div>
                </div>

                <div v-if="result.sharepoint_url" class="result-link-row">
                  <span class="result-label">Archivo en SharePoint</span>
                  <a
                    :href="result.sharepoint_url"
                    target="_blank"
                    rel="noopener noreferrer"
                    class="result-link-btn"
                  >
                    Abrir archivo
                  </a>
                </div>
              </div>

              <div v-else-if="generationStatus === 'error'" class="result-panel error-box">
                <div class="result-header">
                  <div>
                    <p class="result-kicker error">Último resultado</p>
                    <h3 class="result-title">No se pudo completar la generación</h3>
                  </div>
                  <span class="status-pill error">Error</span>
                </div>

                <div class="empty-state small-state error-state">
                  {{ errorMessage || 'Ocurrió un error durante el proceso.' }}
                </div>
              </div>

              <div v-else class="empty-state">
                No se ha generado ninguna lista todavía.
              </div>
          </div>
        </div>

            <!-- History Card -->
            <div class="card dashboard-card">
            <div class="section-header">
              <h2>Actividad reciente</h2>
              <p>Últimas listas generadas en este navegador.</p>
            </div>

            <div v-if="generationHistory.length > 0" class="history-list">
              <div
                v-for="item in generationHistory"
                :key="item.id"
                class="history-item"
              >
                <div class="history-item-main">
                  <div class="history-top-row">
                    <span class="history-list-name">{{ item.list_name }}</span>
                    <span class="history-status">{{ item.status }}</span>
                  </div>

                  <div class="history-meta">
                    <span>{{ item.file_name }}</span>
                    <span>{{ item.generated_at }}</span>
                    <span>{{ item.order_size_label }}</span>
                  </div>
                </div>

                <a
                  v-if="item.sharepoint_url"
                  :href="item.sharepoint_url"
                  target="_blank"
                  rel="noopener noreferrer"
                  class="history-link-btn"
                >
                  Abrir
                </a>
              </div>
            </div>

            <div v-else class="empty-state">
              No hay actividad reciente todavía.
            </div>

            <div class="user-chip" v-if="currentUser">
              {{ currentUser.email }} · {{ currentUser.role }}
            </div>
          </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { fetchLists, generateList, fetchCurrentUser } from '../services/apiService'
import { logoutUser, getCurrentUser } from '../services/authService'

const router = useRouter()

const lists = ref([])
const selectedList = ref('')
const selectedOrderSizeCode = ref('')
const loadingLists = ref(false)
const isProcessing = ref(false)
const statusMessage = ref('')
const errorMessage = ref('')
const result = ref(null)
const userEmail = ref('')
const generationTimestamp = ref('')
const generationStatus = ref('')
const generationHistory = ref([])
const HISTORY_KEY = 'price_list_generation_history'
const currentUser = ref(null)
const isAdmin = ref(false)

const availableOrderSizes = computed(() => {
  const selected = lists.value.find((item) => item.name === selectedList.value)
  return selected?.order_sizes || []
})

const handleListChange = () => {
  selectedOrderSizeCode.value = ''
}

const resolveIsAdmin = (me) => {
  if (!me) return false
  const role = String(me.role || '').toLowerCase()
  return role === 'admin' || role === 'administrator' || role === 'administrador'
}

const goToLogin = async () => {
  try {
    await logoutUser()
    router.push('/login')
  } catch (error) {
    errorMessage.value = 'Error al cerrar sesión.'
  }
}

const loadLists = async () => {
  loadingLists.value = true
  errorMessage.value = ''

  try {
    const data = await fetchLists()
    lists.value = data.lists || []
  } catch (error) {
    errorMessage.value = error.message || 'Error al cargar las listas'
  } finally {
    loadingLists.value = false
  }
}

const loadUserProfile = async () => {
  const user = getCurrentUser()
  userEmail.value = user?.email || ''

  try {
    const me = await fetchCurrentUser()
    currentUser.value = me
    isAdmin.value = resolveIsAdmin(me)
    userEmail.value = me.email || userEmail.value
  } catch (error) {
    currentUser.value = null
    isAdmin.value = false
    errorMessage.value = error.message || 'No se pudo cargar el perfil'
  }
}

const handleGenerateList = async () => {
  result.value = null
  errorMessage.value = ''
  statusMessage.value = ''
  generationTimestamp.value = ''
  generationStatus.value = 'processing'
  isProcessing.value = true

  try {
    statusMessage.value = `Generando ${selectedList.value} (${selectedOrderSizeCode.value})...`

    const data = await generateList(selectedList.value, selectedOrderSizeCode.value)
    result.value = data
    addHistoryItem(data)
    generationTimestamp.value = new Date().toLocaleString()
    generationStatus.value = 'success'
    statusMessage.value = data.message || 'Lista generada correctamente.'
  } catch (error) {
    generationStatus.value = 'error'
    errorMessage.value = error.message || 'Ocurrió un error al generar la lista.'
    statusMessage.value = ''
  } finally {
    isProcessing.value = false
  }
}

const loadGenerationHistory = () => {
  try {
    const saved = localStorage.getItem(HISTORY_KEY)
    generationHistory.value = saved ? JSON.parse(saved) : []
  } catch (error) {
    generationHistory.value = []
  }
}

const saveGenerationHistory = () => {
  localStorage.setItem(HISTORY_KEY, JSON.stringify(generationHistory.value))
}

const addHistoryItem = (data) => {
  const item = {
    id: Date.now(),
    list_name: selectedList.value,
    order_size_label: data.order_size_label || selectedOrderSizeCode.value,
    file_name: data.file_name || '',
    sharepoint_url: data.sharepoint_url || '',
    generated_at: new Date().toLocaleString(),
    status: 'Exitoso',
  }

  generationHistory.value.unshift(item)
  generationHistory.value = generationHistory.value.slice(0, 10)
  saveGenerationHistory()
}

onMounted(() => {
  loadLists()
  loadGenerationHistory()
  loadUserProfile()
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

/* Content Grid */
.content-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1.5rem;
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
  width: 44px;
  height: 44px;
  background: #FEE2E2;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.card-icon svg {
  width: 22px;
  height: 22px;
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

/* Form Elements */
.input-group {
  margin-bottom: 1.25rem;
}

.input-label {
  display: block;
  font-size: 0.875rem;
  font-weight: 500;
  color: var(--gray-700);
  margin-bottom: 0.5rem;
}

.select-wrapper {
  position: relative;
}

.form-select {
  width: 100%;
  padding: 0.875rem 2.5rem 0.875rem 1rem;
  font-size: 0.9375rem;
  border: 2px solid var(--gray-200);
  border-radius: 12px;
  background: var(--gray-50);
  color: var(--gray-900);
  cursor: pointer;
  appearance: none;
  transition: all 0.2s ease;
}

.form-select:focus {
  outline: none;
  border-color: #DC2626;
  background: var(--white);
  box-shadow: 0 0 0 4px rgba(220, 38, 38, 0.1);
}

.form-select:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.select-arrow {
  position: absolute;
  right: 14px;
  top: 50%;
  transform: translateY(-50%);
  width: 20px;
  height: 20px;
  color: var(--gray-400);
  pointer-events: none;
}

/* Primary Button */
.primary-btn {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  padding: 0.875rem 1.5rem;
  font-size: 1rem;
  font-weight: 600;
  color: var(--white);
  background: linear-gradient(135deg, #DC2626 0%, #B91C1C 100%);
  border: none;
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.2s ease;
}

.primary-btn:hover:not(:disabled) {
  transform: translateY(-1px);
  box-shadow: 0 8px 20px rgba(220, 38, 38, 0.35);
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
  stroke-dasharray: 50;
  stroke-dashoffset: 20;
}

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

/* Status Messages */
.status-message {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 1rem;
  margin-top: 1rem;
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

/* Result Panel */
.result-panel {
  background: #D1FAE5;
  border: 1px solid #A7F3D0;
  border-radius: 12px;
  padding: 1rem;
}

.result-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.75rem 0;
}

.result-label {
  font-size: 0.875rem;
  color: #065F46;
  font-weight: 500;
}

.result-value {
  font-size: 0.875rem;
  color: #064E3B;
  font-weight: 600;
}

.result-divider {
  height: 1px;
  background: #A7F3D0;
}

.result-link {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.875rem;
  color: #065F46;
  font-weight: 600;
  text-decoration: none;
  transition: color 0.15s ease;
}

.result-link:hover {
  color: #047857;
}

.link-icon {
  width: 16px;
  height: 16px;
}

/* Empty State */
.empty-state {
  text-align: center;
  padding: 2rem;
}

.empty-icon {
  width: 64px;
  height: 64px;
  margin: 0 auto 1rem;
  background: var(--gray-100);
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.empty-icon svg {
  width: 32px;
  height: 32px;
  color: var(--gray-400);
}

.empty-text {
  font-size: 0.9375rem;
  font-weight: 500;
  color: var(--gray-700);
  margin-bottom: 0.25rem;
}

.empty-hint {
  font-size: 0.875rem;
  color: var(--gray-500);
}

/* Responsive */
@media (max-width: 1024px) {
  .content-grid {
    grid-template-columns: 1fr;
  }

  .header-stats {
    display: none;
  }
}

@media (max-width: 768px) {
  .sidebar {
    transform: translateX(-100%);
  }

  .main-content {
    margin-left: 0;
  }

  .content-header {
    padding: 1.5rem;
  }

  .header-title {
    font-size: 1.5rem;
  }
}

.result-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 16px;
  margin-bottom: 20px;
}

.result-kicker {
  margin: 0 0 6px 0;
  font-size: 12px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: #15803d;
}

.result-title {
  margin: 0;
  font-size: 22px;
  font-weight: 700;
  color: #111827;
}

.status-pill {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 8px 12px;
  border-radius: 999px;
  font-size: 12px;
  font-weight: 700;
  white-space: nowrap;
}

.status-pill.success {
  background: #dcfce7;
  color: #166534;
  border: 1px solid #bbf7d0;
}

.result-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
}

.result-card-item {
  display: flex;
  flex-direction: column;
  gap: 6px;
  padding: 14px;
  border-radius: 14px;
  background: rgba(255, 255, 255, 0.65);
  border: 1px solid rgba(22, 101, 52, 0.12);
}

.result-label {
  font-size: 12px;
  font-weight: 700;
  color: #6b7280;
  text-transform: uppercase;
  letter-spacing: 0.04em;
}

.result-value {
  font-size: 14px;
  font-weight: 600;
  color: #111827;
  word-break: break-word;
}

.result-link-row {
  margin-top: 18px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  padding-top: 18px;
  border-top: 1px solid rgba(17, 24, 39, 0.08);
}

.result-link-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 10px 14px;
  border-radius: 10px;
  background: #0a66c2;
  color: white;
  font-weight: 700;
  text-decoration: none;
}

.result-link-btn:hover {
  background: #084f97;
  text-decoration: none;
}

@media (max-width: 768px) {
  .result-grid {
    grid-template-columns: 1fr;
  }

  .result-header,
  .result-link-row {
    flex-direction: column;
    align-items: flex-start;
  }
}

.result-kicker.success {
  color: #15803d;
}

.result-kicker.info {
  color: #1d4ed8;
}

.result-kicker.error {
  color: #b91c1c;
}

.status-pill.processing {
  background: #dbeafe;
  color: #1d4ed8;
  border: 1px solid #bfdbfe;
}

.status-pill.error {
  background: #fee2e2;
  color: #b91c1c;
  border: 1px solid #fecaca;
}

.small-state {
  min-height: 120px;
}

.error-state {
  color: #991b1b;
  background: rgba(255, 255, 255, 0.45);
}

.history-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.history-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  padding: 14px 16px;
  border-radius: 14px;
  background: #f8fbff;
  border: 1px solid #dbe7f3;
}

.history-item-main {
  flex: 1;
  min-width: 0;
}

.history-top-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  margin-bottom: 8px;
}

.history-list-name {
  font-weight: 700;
  color: #111827;
}

.history-status {
  font-size: 12px;
  font-weight: 700;
  color: #166534;
  background: #dcfce7;
  border: 1px solid #bbf7d0;
  border-radius: 999px;
  padding: 6px 10px;
  white-space: nowrap;
}

.history-meta {
  display: flex;
  flex-direction: column;
  gap: 4px;
  color: #6b7280;
  font-size: 13px;
  word-break: break-word;
}

.history-link-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 10px 14px;
  border-radius: 10px;
  background: #0a66c2;
  color: #ffffff;
  font-weight: 700;
  text-decoration: none;
  white-space: nowrap;
}

.history-link-btn:hover {
  background: #084f97;
  text-decoration: none;
}

@media (max-width: 768px) {
  .history-item,
  .history-top-row {
    flex-direction: column;
    align-items: flex-start;
  }

  .history-link-btn {
    width: 100%;
  }
}
</style>
