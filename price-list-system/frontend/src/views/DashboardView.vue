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
        <router-link v-if="currentUser && currentUser.role === 'admin'" to="/settings" class="nav-item">
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <circle cx="12" cy="12" r="3"></circle>
            <path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z"></path>
          </svg>
          Configuracion
        </router-link>
      </nav>

      <div class="sidebar-footer">
        <div class="user-info" v-if="userEmail">
          <div class="user-avatar">
            {{ userEmail.charAt(0).toUpperCase() }}
          </div>
          <div class="user-details">
            <span class="user-email">{{ userEmail }}</span>
            <span class="user-role">{{ currentUser?.role || 'user' }}</span>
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
              <polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon>
            </svg>
            Herramienta Interna
          </span>
          <h1 class="header-title">Generador de Listas de Precios</h1>
          <p class="header-subtitle">
            Genera listas de precios en Excel desde Sellercloud y subalas a SharePoint.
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
              <span class="stat-label">Listas Disponibles</span>
            </div>
          </div>
          <div class="stat-card">
            <div class="stat-icon success">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path>
                <polyline points="22 4 12 14.01 9 11.01"></polyline>
              </svg>
            </div>
            <div class="stat-content">
              <span class="stat-value">{{ generationHistory.length }}</span>
              <span class="stat-label">Generadas Hoy</span>
            </div>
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
              <p class="card-subtitle">Selecciona la lista y el tamano de la orden para iniciar el proceso.</p>
            </div>
          </div>

          <div class="card-body">
            <div class="input-group">
              <label for="list" class="input-label">
                <svg class="label-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                  <polyline points="14 2 14 8 20 8"></polyline>
                </svg>
                Seleccionar lista de precios
              </label>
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
              <label for="order-size" class="input-label">
                <svg class="label-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                  <line x1="3" y1="9" x2="21" y2="9"></line>
                  <line x1="9" y1="21" x2="9" y2="9"></line>
                </svg>
                Tamano de la orden
              </label>
              <div class="select-wrapper">
                <select
                  id="order-size"
                  v-model="selectedOrderSizeCode"
                  class="form-select"
                  :disabled="!selectedList || isProcessing"
                >
                  <option disabled value="">
                    {{ selectedList ? 'Elige un tamano de orden' : 'Primero selecciona una lista' }}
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
              class="primary-btn generate-btn"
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
            <!-- Processing State -->
            <Transition name="fade" mode="out-in">
              <div v-if="generationStatus === 'processing'" class="result-panel info-box" key="processing">
                <div class="result-header">
                  <div>
                    <p class="result-kicker info">Proceso en curso</p>
                    <h3 class="result-title">Generando lista</h3>
                  </div>
                  <span class="status-pill processing">
                    <svg class="pill-spinner" viewBox="0 0 24 24">
                      <circle class="spinner-circle" cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="3"></circle>
                    </svg>
                    Procesando
                  </span>
                </div>
                <div class="processing-animation">
                  <div class="processing-bar"></div>
                </div>
                <p class="processing-text">Estamos generando el archivo y preparando el resultado...</p>
              </div>

              <!-- Success State -->
              <div v-else-if="generationStatus === 'success' && result" class="result-panel success-box" key="success">
                <div class="result-header">
                  <div>
                    <p class="result-kicker success">Ultimo resultado</p>
                    <h3 class="result-title">Generacion completada</h3>
                  </div>
                  <span class="status-pill success">
                    <svg class="pill-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                      <polyline points="20 6 9 17 4 12"></polyline>
                    </svg>
                    Exitoso
                  </span>
                </div>

                <div class="result-grid">
                  <div class="result-card-item">
                    <span class="result-label">Lista seleccionada</span>
                    <span class="result-value">{{ selectedList }}</span>
                  </div>
                  <div class="result-card-item" v-if="result?.order_size_label">
                    <span class="result-label">Tamano de orden</span>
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
                </div>

                <div v-if="result?.sharepoint_url && result?.file_name" class="result-link-row">
                  <span class="result-label">Archivo en SharePoint</span>
                  <button
                    type="button"
                    class="result-link-btn"
                    @click="downloadFile(result.file_name)"
                  >
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                      <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path>
                      <polyline points="15 3 21 3 21 9"></polyline>
                      <line x1="10" y1="14" x2="21" y2="3"></line>
                    </svg>
                    Abrir archivo
                  </button>
                </div>
              </div>

              <!-- Error State -->
              <div v-else-if="generationStatus === 'error'" class="result-panel error-box" key="error">
                <div class="result-header">
                  <div>
                    <p class="result-kicker error">Ultimo resultado</p>
                    <h3 class="result-title">No se pudo completar</h3>
                  </div>
                  <span class="status-pill error">
                    <svg class="pill-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                      <line x1="18" y1="6" x2="6" y2="18"></line>
                      <line x1="6" y1="6" x2="18" y2="18"></line>
                    </svg>
                    Error
                  </span>
                </div>
                <p class="error-message">{{ errorMessage || 'Ocurrio un error durante el proceso.' }}</p>
              </div>

              <!-- Empty State -->
              <div v-else class="empty-state" key="empty">
                <div class="empty-icon">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
                    <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                    <polyline points="14 2 14 8 20 8"></polyline>
                    <line x1="16" y1="13" x2="8" y2="13"></line>
                    <line x1="16" y1="17" x2="8" y2="17"></line>
                  </svg>
                </div>
                <p class="empty-text">No se ha generado ninguna lista todavia</p>
                <p class="empty-hint">Selecciona una lista y tamano para comenzar.</p>
              </div>
            </Transition>
          </div>
        </div>

        <!-- History Card -->
        <div class="card history-card full-width">
          <div class="section-header">
            <div class="section-title-row">
              <div class="section-icon">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <circle cx="12" cy="12" r="10"></circle>
                  <polyline points="12 6 12 12 16 14"></polyline>
                </svg>
              </div>
              <div>
                <h2>Actividad reciente</h2>
                <p>Ultimas listas generadas en este navegador.</p>
              </div>
            </div>
          </div>

          <div class="card-body">
            <div v-if="generationHistory.length > 0" class="history-list">
              <TransitionGroup name="list">
                <div
                  v-for="item in generationHistory"
                  :key="item.id"
                  class="history-item"
                >
                  <div class="history-item-icon">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                      <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                      <polyline points="14 2 14 8 20 8"></polyline>
                    </svg>
                  </div>
                  <div class="history-item-main">
                    <div class="history-top-row">
                      <span class="history-list-name">{{ item.list_name }}</span>
                      <span class="history-status">{{ item.status }}</span>
                    </div>
                    <div class="history-meta">
                      <span>{{ item.file_name }}</span>
                      <span class="meta-dot">·</span>
                      <span>{{ item.generated_at }}</span>
                      <span class="meta-dot">·</span>
                      <span>{{ item.order_size_label }}</span>
                    </div>
                  </div>
                  <button
                    v-if="item?.sharepoint_url && item?.file_name"
                    type="button"
                    class="history-link-btn"
                    @click="downloadFile(item.file_name)"
                  >
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                      <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path>
                      <polyline points="15 3 21 3 21 9"></polyline>
                      <line x1="10" y1="14" x2="21" y2="3"></line>
                    </svg>
                    Abrir
                  </button>
                </div>
              </TransitionGroup>
            </div>

            <div v-else class="empty-state">
              <div class="empty-icon">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
                  <circle cx="12" cy="12" r="10"></circle>
                  <polyline points="12 6 12 12 16 14"></polyline>
                </svg>
              </div>
              <p class="empty-text">No hay actividad reciente</p>
              <p class="empty-hint">Las listas generadas apareceran aqui.</p>
            </div>
          </div>
        </div>
      </div>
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
const selectedList = ref('')
const selectedOrderSizeCode = ref('')
const loadingLists = ref(false)
const isProcessing = ref(false)
const statusMessage = ref('')
const errorMessage = ref('')
const result = ref(null)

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
    if (!data) {
      throw new Error('No se recibio una respuesta valida del servidor.')
    }
    result.value = data
    addHistoryItem(data)
    generationTimestamp.value = new Date().toLocaleString()
    generationStatus.value = 'success'
    statusMessage.value = data.message || 'Lista generada correctamente.'
  } catch (error) {
    generationStatus.value = 'error'
    errorMessage.value = error.message || 'Ocurrio un error al generar la lista.'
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
  if (!data) return

  const item = {
    id: Date.now(),
    list_name: selectedList.value,
    order_size_label: data?.order_size_label || selectedOrderSizeCode.value,
    file_name: data?.file_name || '',
    sharepoint_url: data?.sharepoint_url || '',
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
@import '../assets/styles/main.css';

/* Dashboard-specific styles */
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

.label-icon {
  width: 16px;
  height: 16px;
  margin-right: var(--spacing-2);
  vertical-align: middle;
}

.input-label {
  display: flex;
  align-items: center;
}

.generate-btn {
  width: 100%;
  padding: var(--spacing-4);
  font-size: var(--font-size-base);
}

/* Processing animation */
.processing-animation {
  margin: var(--spacing-4) 0;
  height: 4px;
  background: rgba(59, 130, 246, 0.2);
  border-radius: var(--radius-full);
  overflow: hidden;
}

.processing-bar {
  width: 40%;
  height: 100%;
  background: var(--info);
  border-radius: var(--radius-full);
  animation: processing-slide 1.5s ease-in-out infinite;
}

@keyframes processing-slide {
  0% { transform: translateX(-100%); }
  100% { transform: translateX(350%); }
}

.processing-text {
  font-size: var(--font-size-sm);
  color: var(--info-dark);
  text-align: center;
}

.pill-spinner {
  width: 14px;
  height: 14px;
  animation: spin 1s linear infinite;
  margin-right: var(--spacing-1);
}

.pill-icon {
  width: 14px;
  height: 14px;
  margin-right: var(--spacing-1);
}

.error-message {
  font-size: var(--font-size-sm);
  color: var(--error-dark);
  padding: var(--spacing-4);
  background: rgba(239, 68, 68, 0.1);
  border-radius: var(--radius-md);
}

/* History specific */
.section-title-row {
  display: flex;
  align-items: flex-start;
  gap: var(--spacing-3);
}

.section-icon {
  width: 40px;
  height: 40px;
  background: var(--gray-100);
  border-radius: var(--radius-lg);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.section-icon svg {
  width: 20px;
  height: 20px;
  color: var(--gray-500);
}

.history-item-icon {
  width: 40px;
  height: 40px;
  background: var(--fcb-red-light);
  border-radius: var(--radius-md);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.history-item-icon svg {
  width: 18px;
  height: 18px;
  color: var(--fcb-red);
}

.history-item {
  display: flex;
  align-items: center;
  gap: var(--spacing-3);
}

.meta-dot {
  color: var(--gray-300);
}

.history-link-btn {
  display: inline-flex;
  align-items: center;
  gap: var(--spacing-1);
}

.history-link-btn svg {
  width: 14px;
  height: 14px;
}

.full-width {
  grid-column: 1 / -1;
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

.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.3s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

.list-enter-active,
.list-leave-active {
  transition: all 0.3s ease;
}

.list-enter-from {
  opacity: 0;
  transform: translateX(-20px);
}

.list-leave-to {
  opacity: 0;
  transform: translateX(20px);
}
</style>
