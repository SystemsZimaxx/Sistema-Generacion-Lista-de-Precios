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
          Configuracion
        </a>
      </nav>

      <div class="sidebar-footer">
        <div class="user-info" v-if="currentUser">
          <div class="user-avatar">
            {{ currentUser.email?.charAt(0).toUpperCase() || 'U' }}
          </div>
          <div class="user-details">
            <span class="user-email">{{ currentUser.email }}</span>
            <span class="user-role">{{ currentUser.role }}</span>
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
      <header class="settings-header">
        <div class="header-top">
          <div class="header-info">
            <span class="header-badge">
              <svg class="badge-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <circle cx="12" cy="12" r="3"></circle>
                <path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z"></path>
              </svg>
              Panel de Administracion
            </span>
            <h1 class="header-title">Configuracion del Sistema</h1>
            <p class="header-subtitle">
              Gestiona usuarios, listas y reglas de pricing. Solo administradores tienen acceso a esta seccion.
            </p>
          </div>
        </div>

        <!-- Quick Stats -->
        <div class="quick-stats">
          <div class="quick-stat">
            <div class="quick-stat-icon users">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path>
                <circle cx="9" cy="7" r="4"></circle>
                <path d="M23 21v-2a4 4 0 0 0-3-3.87"></path>
                <path d="M16 3.13a4 4 0 0 1 0 7.75"></path>
              </svg>
            </div>
            <div class="quick-stat-content">
              <span class="quick-stat-value">{{ users.length }}</span>
              <span class="quick-stat-label">Usuarios</span>
            </div>
          </div>
          <div class="quick-stat">
            <div class="quick-stat-icon admins">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path>
              </svg>
            </div>
            <div class="quick-stat-content">
              <span class="quick-stat-value">{{ adminCount }}</span>
              <span class="quick-stat-label">Admins</span>
            </div>
          </div>
          <div class="quick-stat">
            <div class="quick-stat-icon lists">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                <polyline points="14 2 14 8 20 8"></polyline>
              </svg>
            </div>
            <div class="quick-stat-content">
              <span class="quick-stat-value">{{ existingLists.length }}</span>
              <span class="quick-stat-label">Listas</span>
            </div>
          </div>
          <div class="quick-stat">
            <div class="quick-stat-icon pricing">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <line x1="12" y1="1" x2="12" y2="23"></line>
                <path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path>
              </svg>
            </div>
            <div class="quick-stat-content">
              <span class="quick-stat-value">{{ pricingRules.length }}</span>
              <span class="quick-stat-label">Reglas</span>
            </div>
          </div>
        </div>
      </header>

      <!-- Settings Layout -->
      <div class="settings-layout">
        <!-- Settings Navigation -->
        <nav class="settings-nav">
          <button
            v-for="section in sections"
            :key="section.id"
            class="settings-nav-item"
            :class="{ active: activeSection === section.id }"
            @click="activeSection = section.id"
          >
            <div class="nav-item-icon" :class="section.id">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" v-html="section.iconPath"></svg>
            </div>
            <div class="nav-item-content">
              <span class="nav-item-title">{{ section.title }}</span>
              <span class="nav-item-description">{{ section.description }}</span>
            </div>
            <svg class="nav-item-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <polyline points="9 18 15 12 9 6"></polyline>
            </svg>
          </button>
        </nav>

        <!-- Settings Content -->
        <div class="settings-content">
          <!-- Global Messages -->
          <Transition name="slide-down">
            <div v-if="message" class="global-message success">
              <svg class="message-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path>
                <polyline points="22 4 12 14.01 9 11.01"></polyline>
              </svg>
              <span>{{ message }}</span>
              <button class="message-close" @click="message = ''">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <line x1="18" y1="6" x2="6" y2="18"></line>
                  <line x1="6" y1="6" x2="18" y2="18"></line>
                </svg>
              </button>
            </div>
          </Transition>

          <Transition name="slide-down">
            <div v-if="errorMessage" class="global-message error">
              <svg class="message-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <circle cx="12" cy="12" r="10"></circle>
                <line x1="15" y1="9" x2="9" y2="15"></line>
                <line x1="9" y1="9" x2="15" y2="15"></line>
              </svg>
              <span>{{ errorMessage }}</span>
              <button class="message-close" @click="errorMessage = ''">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <line x1="18" y1="6" x2="6" y2="18"></line>
                  <line x1="6" y1="6" x2="18" y2="18"></line>
                </svg>
              </button>
            </div>
          </Transition>

          <!-- Section: Users -->
          <Transition name="fade" mode="out-in">
            <div v-if="activeSection === 'users'" key="users" class="section-panel">
              <div class="panel-header">
                <h2 class="panel-title">Gestion de Usuarios</h2>
                <p class="panel-description">Crea, edita y administra los usuarios del sistema.</p>
              </div>

              <div class="panel-grid">
                <!-- Create User Form -->
                <div class="panel-card form-card">
                  <div class="card-header-inline">
                    <div class="card-icon primary">
                      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <path d="M16 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path>
                        <circle cx="8.5" cy="7" r="4"></circle>
                        <line x1="20" y1="8" x2="20" y2="14"></line>
                        <line x1="23" y1="11" x2="17" y2="11"></line>
                      </svg>
                    </div>
                    <h3>Nuevo Usuario</h3>
                  </div>

                  <form class="compact-form" @submit.prevent="handleCreateUser">
                    <div class="form-field">
                      <label>Correo electronico</label>
                      <div class="input-with-icon">
                        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                          <path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path>
                          <polyline points="22,6 12,13 2,6"></polyline>
                        </svg>
                        <input v-model="newUser.email" type="email" placeholder="usuario@empresa.com" required />
                      </div>
                    </div>

                    <div class="form-field">
                      <label>Contrasena temporal</label>
                      <div class="input-with-icon">
                        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                          <rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect>
                          <path d="M7 11V7a5 5 0 0 1 10 0v4"></path>
                        </svg>
                        <input v-model="newUser.password" type="password" placeholder="Contrasena segura" required />
                      </div>
                    </div>

                    <div class="form-field">
                      <label>Rol</label>
                      <div class="role-selector">
                        <button
                          type="button"
                          class="role-option"
                          :class="{ active: newUser.role === 'user' }"
                          @click="newUser.role = 'user'"
                        >
                          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                            <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path>
                            <circle cx="12" cy="7" r="4"></circle>
                          </svg>
                          Usuario
                        </button>
                        <button
                          type="button"
                          class="role-option admin"
                          :class="{ active: newUser.role === 'admin' }"
                          @click="newUser.role = 'admin'"
                        >
                          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                            <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path>
                          </svg>
                          Admin
                        </button>
                      </div>
                    </div>

                    <button type="submit" class="submit-btn" :disabled="isCreating">
                      <svg v-if="isCreating" class="spinner" viewBox="0 0 24 24">
                        <circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="3"></circle>
                      </svg>
                      <svg v-else viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <line x1="12" y1="5" x2="12" y2="19"></line>
                        <line x1="5" y1="12" x2="19" y2="12"></line>
                      </svg>
                      {{ isCreating ? 'Creando...' : 'Crear Usuario' }}
                    </button>
                  </form>
                </div>

                <!-- Users List -->
                <div class="panel-card list-card">
                  <div class="card-header-inline">
                    <div class="card-icon success">
                      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path>
                        <circle cx="9" cy="7" r="4"></circle>
                        <path d="M23 21v-2a4 4 0 0 0-3-3.87"></path>
                        <path d="M16 3.13a4 4 0 0 1 0 7.75"></path>
                      </svg>
                    </div>
                    <h3>Usuarios Registrados</h3>
                    <span class="card-count">{{ users.length }}</span>
                  </div>

                  <div v-if="isLoadingUsers" class="loading-state-compact">
                    <svg class="spinner" viewBox="0 0 24 24">
                      <circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="3"></circle>
                    </svg>
                    <span>Cargando usuarios...</span>
                  </div>

                  <div v-else-if="users.length > 0" class="users-grid">
                    <TransitionGroup name="list">
                      <div v-for="user in users" :key="user.uid" class="user-card">
                        <div class="user-card-main">
                          <div class="user-card-avatar" :class="{ admin: user.role === 'admin' }">
                            {{ user.email?.charAt(0).toUpperCase() || 'U' }}
                          </div>
                          <div class="user-card-info">
                            <span class="user-card-email">{{ user.email }}</span>
                            <span class="user-card-meta">
                              <span :class="['user-role-tag', user.role]">
                                {{ user.role === 'admin' ? 'Administrador' : 'Usuario' }}
                              </span>
                            </span>
                          </div>
                        </div>
                        <div class="user-card-actions">
                          <button class="icon-btn" @click="handleChangeRole(user)" title="Cambiar rol">
                            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                              <path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"></path>
                              <path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"></path>
                            </svg>
                          </button>
                          <button
                            class="icon-btn danger"
                            :disabled="user.uid === currentUser?.uid"
                            @click="openDeleteModal(user)"
                            title="Eliminar usuario"
                          >
                            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                              <polyline points="3 6 5 6 21 6"></polyline>
                              <path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"></path>
                            </svg>
                          </button>
                        </div>
                      </div>
                    </TransitionGroup>
                  </div>

                  <div v-else class="empty-state-compact">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
                      <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path>
                      <circle cx="9" cy="7" r="4"></circle>
                    </svg>
                    <p>No hay usuarios registrados</p>
                  </div>
                </div>
              </div>
            </div>
          </Transition>

          <!-- Section: Lists -->
          <Transition name="fade" mode="out-in">
            <div v-if="activeSection === 'lists'" key="lists" class="section-panel">
              <div class="panel-header">
                <h2 class="panel-title">Gestion de Listas</h2>
                <p class="panel-description">Configura las listas de precios disponibles en el sistema.</p>
              </div>

              <div class="panel-grid">
                <!-- Create List Form -->
                <div class="panel-card form-card">
                  <div class="card-header-inline">
                    <div class="card-icon primary">
                      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                        <polyline points="14 2 14 8 20 8"></polyline>
                        <line x1="12" y1="18" x2="12" y2="12"></line>
                        <line x1="9" y1="15" x2="15" y2="15"></line>
                      </svg>
                    </div>
                    <h3>Nueva Lista</h3>
                  </div>

                  <form class="compact-form" @submit.prevent="handleCreateList">
                    <div class="form-row-2">
                      <div class="form-field">
                        <label>Nombre visible</label>
                        <input v-model="newList.name" type="text" placeholder="Ej: USA" required />
                      </div>
                      <div class="form-field">
                        <label>Codigo</label>
                        <input v-model="newList.code" type="text" placeholder="US" required />
                      </div>
                    </div>

                    <div class="form-field">
                      <label>Nombre interno del archivo</label>
                      <input v-model="newList.file_name" type="text" placeholder="Lista_US" required />
                    </div>

                    <div class="form-row-3">
                      <div class="form-field">
                        <label>View asociado (SellerCloud)</label>
                        <select v-model="newList.view_id" required :disabled="loadingViews">
                          <option value="" disabled>{{ loadingViews ? 'Cargando views...' : 'Selecciona un view' }}</option>
                          <option v-for="view in sellerCloudViews" :key="view.ID" :value="view.ID">
                            {{ view.Name }} (#{{ view.ID }})
                          </option>
                        </select>
                      </div>
                      <div class="form-field">
                        <label>Orden</label>
                        <input v-model="newList.sort_order" type="number" placeholder="1" required />
                      </div>
                      <div class="form-field">
                        <label>Estado</label>
                        <select v-model="newList.active">
                          <option :value="true">Activa</option>
                          <option :value="false">Inactiva</option>
                        </select>
                      </div>
                    </div>

                    <button type="submit" class="submit-btn">
                      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <line x1="12" y1="5" x2="12" y2="19"></line>
                        <line x1="5" y1="12" x2="19" y2="12"></line>
                      </svg>
                      Crear Lista
                    </button>
                  </form>
                </div>

                <!-- Existing Lists -->
                <div class="panel-card list-card">
                  <div class="card-header-inline">
                    <div class="card-icon info">
                      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                        <polyline points="14 2 14 8 20 8"></polyline>
                        <line x1="16" y1="13" x2="8" y2="13"></line>
                        <line x1="16" y1="17" x2="8" y2="17"></line>
                      </svg>
                    </div>
                    <h3>Listas Existentes</h3>
                    <span class="card-count">{{ existingLists.length }}</span>
                  </div>

                  <div v-if="loadingAdminLists" class="loading-state-compact">
                    <svg class="spinner" viewBox="0 0 24 24">
                      <circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="3"></circle>
                    </svg>
                    <span>Cargando listas...</span>
                  </div>

                  <div v-else-if="existingLists.length > 0" class="config-list">
                    <div
                      v-for="list in existingLists"
                      :key="list.code"
                      class="config-item"
                      :class="{ editing: editingListCode === list.code }"
                    >
                      <template v-if="editingListCode !== list.code">
                        <div class="config-item-header">
                          <div class="config-item-title">
                            <span class="config-name">{{ list.name }}</span>
                            <span class="config-code">{{ list.code }}</span>
                            <span class="config-status" :class="{ active: list.active }">
                              {{ list.active ? 'Activa' : 'Inactiva' }}
                            </span>
                          </div>
                          <div class="config-item-actions">
                            <button class="text-btn" @click="startEditList(list)">Editar</button>
                            <button
                              class="text-btn"
                              :class="list.active ? 'warning' : 'success'"
                              @click="handleToggleListActive(list)"
                            >
                              {{ list.active ? 'Desactivar' : 'Activar' }}
                            </button>
                            <button
                              class="danger-btn"
                              type="button"
                              @click="openDeleteListModal(list)"
                            >
                              Eliminar
                            </button>
                          </div>
                        </div>
                        <div class="config-item-meta">
                          <span><strong>Archivo:</strong> {{ list.file_name }}</span>
                          <span><strong>View ID:</strong> {{ list.view_id }}</span>
                          <span><strong>Orden:</strong> {{ list.sort_order }}</span>
                        </div>
                      </template>

                      <form v-else class="inline-edit-form" @submit.prevent="handleUpdateList(list.code)">
                        <div class="form-row-2">
                          <div class="form-field">
                            <label>Nombre</label>
                            <input v-model="editingList.name" type="text" required />
                          </div>
                          <div class="form-field">
                            <label>Archivo</label>
                            <input v-model="editingList.file_name" type="text" required />
                          </div>
                        </div>
                        <div class="form-row-3">
                          <div class="form-field">
                            <label>View asociado (SellerCloud)</label>
                            <select v-model="editingList.view_id" required :disabled="loadingViews">
                              <option value="" disabled>{{ loadingViews ? 'Cargando views...' : 'Selecciona un view' }}</option>
                              <option v-for="view in sellerCloudViews" :key="view.ID" :value="view.ID">
                                {{ view.Name }} (#{{ view.ID }})
                              </option>
                            </select>
                          </div>
                          <div class="form-field">
                            <label>Orden</label>
                            <input v-model="editingList.sort_order" type="number" required />
                          </div>
                          <div class="form-field">
                            <label>Estado</label>
                            <select v-model="editingList.active">
                              <option :value="true">Activa</option>
                              <option :value="false">Inactiva</option>
                            </select>
                          </div>
                        </div>
                        <div class="inline-edit-actions">
                          <button type="submit" class="small-btn primary">Guardar</button>
                          <button type="button" class="small-btn" @click="cancelEditList">Cancelar</button>
                        </div>
                      </form>
                    </div>
                  </div>

                  <div v-else class="empty-state-compact">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
                      <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                      <polyline points="14 2 14 8 20 8"></polyline>
                    </svg>
                    <p>No hay listas configuradas</p>
                  </div>
                </div>
              </div>
            </div>
          </Transition>

          <!-- Section: Pricing Rules -->
          <Transition name="fade" mode="out-in">
            <div v-if="activeSection === 'pricing'" key="pricing" class="section-panel">
              <div class="panel-header">
                <h2 class="panel-title">Reglas de Pricing</h2>
                <p class="panel-description">Define las ganancias segun el tamano de la orden y el costo promedio.</p>
              </div>

              <div class="panel-grid">
                <!-- Create Pricing Rule Form -->
                <div class="panel-card form-card">
                  <div class="card-header-inline">
                    <div class="card-icon primary">
                      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <line x1="12" y1="1" x2="12" y2="23"></line>
                        <path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path>
                      </svg>
                    </div>
                    <h3>Nueva Regla</h3>
                  </div>

                  <form class="compact-form" @submit.prevent="handleCreatePricingRule">
                    <div class="form-row-2">
                      <div class="form-field">
                        <label>Lista</label>
                        <select v-model="newPricingRule.list_code" required>
                          <option disabled value="">Selecciona una lista</option>
                          <option v-for="list in availableLists" :key="list.code" :value="list.code">
                            {{ list.name }} ({{ list.code }})
                          </option>
                        </select>
                      </div>
                      <div class="form-field">
                          <label>Monto Min. ($)</label>
                          <input v-model="newPricingRule.min_amount" type="number" placeholder="2000" required />
                        </div>
                      </div>

                      <div class="form-field">
                        <label>Monto Max. ($) <span style="color: var(--gray-400); font-weight: normal; font-size: 0.85em;">(Opcional)</span></label>
                        <input v-model="newPricingRule.max_amount" type="number" placeholder="15000" />
                      </div>

                    <div class="form-row-2">
                      <div class="form-field">
                        <label>Ganancia (Costo &lt; 50)</label>
                        <div class="input-with-prefix">
                          <span class="input-prefix">$</span>
                          <input v-model="newPricingRule.profit_below_50" type="number" step="0.01" placeholder="1.75" required />
                        </div>
                      </div>
                      <div class="form-field">
                        <label>Ganancia (Costo >= 50)</label>
                        <div class="input-with-prefix">
                          <span class="input-prefix">$</span>
                          <input v-model="newPricingRule.profit_50_or_more" type="number" step="0.01" placeholder="2.50" required />
                        </div>
                      </div>
                    </div>

                    <div class="form-row-2">
                      <div class="form-field">
                        <label>Orden</label>
                        <input v-model="newPricingRule.sort_order" type="number" placeholder="1" required />
                      </div>
                      <div class="form-field">
                        <label>Estado</label>
                        <select v-model="newPricingRule.active">
                          <option :value="true">Activa</option>
                          <option :value="false">Inactiva</option>
                        </select>
                      </div>
                    </div>

                    <button type="submit" class="submit-btn">
                      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <line x1="12" y1="5" x2="12" y2="19"></line>
                        <line x1="5" y1="12" x2="19" y2="12"></line>
                      </svg>
                      Crear Regla
                    </button>
                  </form>
                </div>

                <!-- Existing Pricing Rules -->
                <div class="panel-card list-card">
                  <div class="card-header-inline">
                    <div class="card-icon warning">
                      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
                        <line x1="3" y1="9" x2="21" y2="9"></line>
                        <line x1="9" y1="21" x2="9" y2="9"></line>
                      </svg>
                    </div>
                    <h3>Reglas Existentes</h3>
                    <span class="card-count">{{ pricingRules.length }}</span>
                  </div>

                  <div v-if="pricingRules.length > 0" class="pricing-rules-list">
                    <div
                      v-for="rule in pricingRules"
                      :key="`${rule.list_code}-${rule.order_size_code}`"
                      class="pricing-rule-card"
                    >
                      <div class="pricing-rule-header">
                        <span class="pricing-rule-label">{{ rule.order_size_label }}</span>
                        <span class="pricing-rule-list">{{ rule.list_code }}</span>
                        <span class="config-status" :class="{ active: rule.active }">
                          {{ rule.active ? 'Activa' : 'Inactiva' }}
                        </span>
                      </div>
                      <div class="pricing-rule-values">
                        <div class="pricing-value">
                          <span class="pricing-value-label">Costo &lt; $50</span>
                          <span class="pricing-value-amount">${{ rule.profit_below_50 }}</span>
                        </div>
                        <div class="pricing-value">
                          <span class="pricing-value-label">Costo >= $50</span>
                          <span class="pricing-value-amount">${{ rule.profit_50_or_more }}</span>
                        </div>
                      </div>
                      <div class="pricing-rule-footer">
                        <span class="pricing-rule-code">Codigo: {{ rule.order_size_code }}</span>
                        <button
                          class="text-btn small"
                          :class="rule.active ? 'warning' : 'success'"
                          @click="handleToggleRuleActive(rule)"
                        >
                          {{ rule.active ? 'Desactivar' : 'Activar' }}
                        </button>
                        <button
                          class="danger-btn"
                          type="button"
                          @click="openDeletePricingRuleModal(rule)"
                        >
                          Eliminar
                        </button>
                      </div>
                    </div>
                  </div>

                  <div v-else class="empty-state-compact">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
                      <line x1="12" y1="1" x2="12" y2="23"></line>
                      <path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path>
                    </svg>
                    <p>No hay reglas de pricing</p>
                  </div>
                </div>
              </div>
            </div>
          </Transition>
        </div>
      </div>
    </main>

    <!-- Delete Confirmation Modal -->
    <Transition name="modal">
      <div v-if="showDeleteModal" class="modal-overlay" @click.self="closeDeleteModal">
        <div class="modal-content">
          <div class="modal-icon danger">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <circle cx="12" cy="12" r="10"></circle>
              <line x1="12" y1="8" x2="12" y2="12"></line>
              <line x1="12" y1="16" x2="12.01" y2="16"></line>
            </svg>
          </div>
          <h3 class="modal-title">Eliminar Usuario</h3>
          <p class="modal-text">
            Estas a punto de eliminar a <strong>{{ userToDelete?.email }}</strong>. Esta accion no se puede deshacer.
          </p>
            <div class="modal-actions">
              <button class="modal-btn secondary" @click="closeDeleteModal">
                Cancelar
              </button>
              <button class="modal-btn danger" @click="confirmDeleteUser">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <polyline points="3 6 5 6 21 6"></polyline>
                  <path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"></path>
                </svg>
                Eliminar
              </button>
            </div>
          </div>
        </div>
      </Transition>
    <!-- Delete Config Modal -->
    <Transition name="modal">
      <div v-if="showDeleteConfigModal" class="modal-overlay" @click.self="closeDeleteConfigModal">
        <div class="modal-content">
          <div class="modal-icon danger">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <circle cx="12" cy="12" r="10"></circle>
              <line x1="12" y1="8" x2="12" y2="12"></line>
              <line x1="12" y1="16" x2="12.01" y2="16"></line>
            </svg>
          </div>
          <h3 class="modal-title">Confirmar Eliminación</h3>
          <p class="modal-text">
            ¿Estás seguro de que deseas eliminar <strong>{{ deleteTarget?.label }}</strong>? Esta acción no se puede deshacer.
          </p>
          <div class="modal-actions">
            <button class="modal-btn secondary" @click="closeDeleteConfigModal">
              Cancelar
            </button>
            <button class="modal-btn danger" @click="confirmDeleteConfig">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <polyline points="3 6 5 6 21 6"></polyline>
                <path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"></path>
              </svg>
              Eliminar
            </button>
          </div>
        </div>
      </div>
    </Transition>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import {
  createAdminUser,
  deleteAdminUser,
  fetchAdminUsers,
  fetchCurrentUser,
  updateAdminUserRole,
  fetchAdminLists,
  createAdminList,
  updateAdminList,
  deleteAdminList,
  createAdminPricingRule,
  fetchAdminPricingRules,
  updateAdminPricingRule,
  deleteAdminPricingRule,
  fetchSellerCloudViews
} from '../services/apiService'
import { logoutUser } from '../services/authService'

const router = useRouter()

const isSidebarOpen = ref(false)

// Section management
const activeSection = ref('users')
const sections = [
  {
    id: 'users',
    title: 'Usuarios',
    description: 'Gestiona los usuarios del sistema',
    iconPath: '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><path d="M23 21v-2a4 4 0 0 0-3-3.87"></path><path d="M16 3.13a4 4 0 0 1 0 7.75"></path>'
  },
  {
    id: 'lists',
    title: 'Listas',
    description: 'Configura las listas de precios',
    iconPath: '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line>'
  },
  {
    id: 'pricing',
    title: 'Pricing',
    description: 'Define las reglas de ganancias',
    iconPath: '<line x1="12" y1="1" x2="12" y2="23"></line><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path>'
  }
]

// User state
const users = ref([])
const currentUser = ref(null)
const isLoadingUsers = ref(false)
const isCreating = ref(false)
const message = ref('')
const errorMessage = ref('')
const newUser = ref({ email: '', password: '', role: 'user' })

// Delete modal state
const showDeleteModal = ref(false)
const userToDelete = ref(null)
const showDeleteConfigModal = ref(false)
const deleteTarget = ref(null)

// Lists state
const existingLists = ref([])
const availableLists = ref([])
const sellerCloudViews = ref([])
const loadingViews = ref(false)
const loadingAdminLists = ref(false)
const editingListCode = ref(null)
const editingList = ref({})
const newList = ref({
  name: '',
  code: '',
  file_name: '',
  view_id: null,
  sort_order: 1,
  active: true
})

// Pricing rules state
const pricingRules = ref([])
const newPricingRule = ref({
  list_code: '',
  min_amount: null,
  max_amount: null,
  profit_below_50: null,
  profit_50_or_more: null,
  sort_order: 1,
  active: true
})

const adminCount = computed(() => users.value.filter((u) => u.role === 'admin').length)

const goToLogin = async () => {
  try {
    await logoutUser()
    router.push('/login')
  } catch (error) {
    errorMessage.value = 'Error al cerrar sesion.'
  }
}

const loadCurrentUser = async () => {
  try {
    currentUser.value = await fetchCurrentUser()
  } catch (error) {
    errorMessage.value = 'Error al cargar el perfil.'
  }
}

const loadUsers = async () => {
  isLoadingUsers.value = true
  try {
    const data = await fetchAdminUsers()
    users.value = data.users || []
  } catch (error) {
    errorMessage.value = 'Error al cargar los usuarios.'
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
    message.value = 'Usuario creado correctamente.'
    newUser.value = { email: '', password: '', role: 'user' }
    await loadUsers()
  } catch (error) {
    errorMessage.value = error.message || 'Error al crear el usuario.'
  } finally {
    isCreating.value = false
  }
}

const handleChangeRole = async (user) => {
  const newRole = user.role === 'admin' ? 'user' : 'admin'
  try {
    await updateAdminUserRole(user.uid, newRole)
    await loadUsers()
  } catch (error) {
    errorMessage.value = 'Error al cambiar el rol.'
  }
}

// Lists methods
const loadSellerCloudViews = async () => {
  loadingViews.value = true
  try {
    const data = await fetchSellerCloudViews()
    sellerCloudViews.value = data.views || []
  } catch (error) {
    errorMessage.value = 'Error al cargar los views de SellerCloud.'
  } finally {
    loadingViews.value = false
  }
}

const loadAdminLists = async () => {
  loadingAdminLists.value = true
  try {
    const data = await fetchAdminLists()
    existingLists.value = data.lists || []
    availableLists.value = data.lists || []
  } catch (error) {
    errorMessage.value = 'Error al cargar las listas.'
  } finally {
    loadingAdminLists.value = false
  }
}

const handleCreateList = async () => {
  try {
    await createAdminList(newList.value)
    message.value = 'Lista creada correctamente.'
    newList.value = { name: '', code: '', file_name: '', view_id: null, sort_order: 1, active: true }
    await loadAdminLists()
  } catch (error) {
    errorMessage.value = 'Error al crear la lista.'
  }
}

const startEditList = (list) => {
  editingListCode.value = list.code
  editingList.value = { ...list }
}

const cancelEditList = () => {
  editingListCode.value = null
  editingList.value = {}
}

const handleUpdateList = async (code) => {
  try {
    await updateAdminList(code, editingList.value)
    message.value = 'Lista actualizada correctamente.'
    cancelEditList()
    await loadAdminLists()
  } catch (error) {
    errorMessage.value = 'Error al actualizar la lista.'
  }
}

const handleToggleListActive = async (list) => {
  try {
    await updateAdminList(list.code, { active: !list.active })
    await loadAdminLists()
  } catch (error) {
    errorMessage.value = 'Error al cambiar el estado de la lista.'
  }
}

// Pricing rules methods
const loadPricingRules = async () => {
  try {
    const data = await fetchAdminPricingRules()
    pricingRules.value = data.pricing_rules || []
  } catch (error) {
    errorMessage.value = 'Error al cargar las reglas de pricing.'
  }
}

const handleCreatePricingRule = async () => {
  try {
    const min = Number(newPricingRule.value.min_amount) || 0;
    const max = newPricingRule.value.max_amount ? Number(newPricingRule.value.max_amount) : null;
    
    const formatValue = (val) => {
      if (val >= 1000) {
        const formatted = (val / 1000).toFixed(1).replace(/\.0$/, '');
        return `${formatted}k`;
      }
      return `${val}`;
    };

    let code = '';
    let label = '';

    if (max !== null) {
      code = `${formatValue(min)}_${formatValue(max)}`.replace(/\./g, 'p');
      label = `$${formatValue(min)} - $${formatValue(max)}`;
    } else {
      code = `${formatValue(min)}_plus`.replace(/\./g, 'p');
      label = `$${formatValue(min)}+`;
    }

    const payload = {
      list_code: newPricingRule.value.list_code,
      order_size_code: code,
      order_size_label: label,
      profit_below_50: newPricingRule.value.profit_below_50,
      profit_50_or_more: newPricingRule.value.profit_50_or_more,
      sort_order: newPricingRule.value.sort_order,
      active: newPricingRule.value.active
    }

    await createAdminPricingRule(payload)
    message.value = 'Regla de pricing creada correctamente.'
    newPricingRule.value = {
      list_code: '',
      min_amount: null,
      max_amount: null,
      profit_below_50: null,
      profit_50_or_more: null,
      sort_order: 1,
      active: true
    }
    await loadPricingRules()
  } catch (error) {
    errorMessage.value = 'Error al crear la regla de pricing.'
  }
}

const handleToggleRuleActive = async (rule) => {
  try {
    await updateAdminPricingRule(rule.list_code, rule.order_size_code, { active: !rule.active })
    await loadPricingRules()
  } catch (error) {
    errorMessage.value = error.message || 'Error al cambiar el estado de la regla.'
  }
}

const openDeleteListModal = (list) => {
  deleteTarget.value = {
    type: 'list',
    code: list.code,
    label: list.name,
  }
  showDeleteConfigModal.value = true
}

const openDeletePricingRuleModal = (rule) => {
  deleteTarget.value = {
    type: 'pricing_rule',
    list_code: rule.list_code,
    order_size_code: rule.order_size_code,
    label: `${rule.list_code} - ${rule.order_size_label}`,
  }
  showDeleteConfigModal.value = true
}

const closeDeleteConfigModal = () => {
  showDeleteConfigModal.value = false
  deleteTarget.value = null
}

const openDeleteModal = (user) => {
  if (user) {
    userToDelete.value = user
    showDeleteModal.value = true
  }
}

const closeDeleteModal = () => {
  showDeleteModal.value = false
  userToDelete.value = null
}

const confirmDeleteUser = async () => {
  if (!userToDelete.value) return
  
  try {
    const result = await deleteAdminUser(userToDelete.value.uid)
    if (result.success) {
      message.value = 'Usuario eliminado exitosamente'
      await loadUsers() // Refresh data
    } else {
      errorMessage.value = result.error || 'Error al eliminar usuario'
    }
  } catch (error) {
    errorMessage.value = error.message || 'Error al eliminar usuario'
  } finally {
    closeDeleteModal()
    setTimeout(() => {
      message.value = ''
      errorMessage.value = ''
    }, 5000)
  }
}

const confirmDeleteConfig = async () => {
  if (!deleteTarget.value) return
  
  try {
    if (deleteTarget.value.type === 'list') {
      await deleteAdminList(deleteTarget.value.code)
      message.value = 'Lista eliminada correctamente.'
      await loadAdminLists()
    } else if (deleteTarget.value.type === 'pricing_rule') {
      await deleteAdminPricingRule(deleteTarget.value.list_code, deleteTarget.value.order_size_code)
      message.value = 'Regla de pricing eliminada correctamente.'
      await loadPricingRules()
    }
    closeDeleteConfigModal()
  } catch (error) {
    errorMessage.value = error.message || 'Error al eliminar.'
    closeDeleteConfigModal()
  }
}

onMounted(() => {
  loadCurrentUser()
  loadUsers()
  loadAdminLists()
  loadPricingRules()
  loadSellerCloudViews()
})
</script>

<style scoped>
@import '../assets/styles/main.css';

/* Settings Header */
.settings-header {
  margin-bottom: var(--spacing-6);
}

.header-top {
  margin-bottom: var(--spacing-6);
}

.header-info {
  max-width: 600px;
}

.header-badge {
  display: inline-flex;
  align-items: center;
  gap: var(--spacing-2);
  padding: var(--spacing-1) var(--spacing-3);
  font-size: var(--font-size-xs);
  font-weight: 600;
  color: var(--fcb-red);
  background: var(--fcb-red-light);
  border-radius: var(--radius-full);
  margin-bottom: var(--spacing-3);
}

.badge-icon {
  width: 14px;
  height: 14px;
}

.header-title {
  font-size: var(--font-size-3xl);
  font-weight: 800;
  color: var(--gray-900);
  margin-bottom: var(--spacing-2);
  letter-spacing: -0.02em;
}

.header-subtitle {
  font-size: var(--font-size-base);
  color: var(--gray-500);
  line-height: 1.6;
}

/* Quick Stats */
.quick-stats {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: var(--spacing-4);
}

.quick-stat {
  display: flex;
  align-items: center;
  gap: var(--spacing-3);
  padding: var(--spacing-4);
  background: var(--white);
  border-radius: var(--radius-xl);
  box-shadow: var(--shadow-sm);
  border: 1px solid var(--gray-100);
}

.quick-stat-icon {
  width: 48px;
  height: 48px;
  border-radius: var(--radius-lg);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.quick-stat-icon svg {
  width: 24px;
  height: 24px;
}

.quick-stat-icon.users {
  background: linear-gradient(135deg, #EFF6FF 0%, #DBEAFE 100%);
  color: #2563EB;
}

.quick-stat-icon.admins {
  background: linear-gradient(135deg, var(--fcb-red-light) 0%, #FEE2E2 100%);
  color: var(--fcb-red);
}

.quick-stat-icon.lists {
  background: linear-gradient(135deg, #F0FDF4 0%, #DCFCE7 100%);
  color: #16A34A;
}

.quick-stat-icon.pricing {
  background: linear-gradient(135deg, #FFFBEB 0%, #FEF3C7 100%);
  color: #D97706;
}

.quick-stat-content {
  display: flex;
  flex-direction: column;
}

.quick-stat-value {
  font-size: var(--font-size-2xl);
  font-weight: 700;
  color: var(--gray-900);
  line-height: 1;
}

.quick-stat-label {
  font-size: var(--font-size-sm);
  color: var(--gray-500);
  margin-top: var(--spacing-1);
}

/* Settings Layout */
.settings-layout {
  display: grid;
  grid-template-columns: 280px 1fr;
  gap: var(--spacing-6);
}

/* Settings Navigation */
.settings-nav {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-2);
  position: sticky;
  top: var(--spacing-6);
  height: fit-content;
}

.settings-nav-item {
  display: flex;
  align-items: center;
  gap: var(--spacing-3);
  padding: var(--spacing-4);
  background: var(--white);
  border: 1px solid var(--gray-200);
  border-radius: var(--radius-xl);
  cursor: pointer;
  transition: all var(--transition-fast);
  text-align: left;
}

.settings-nav-item:hover {
  border-color: var(--gray-300);
  box-shadow: var(--shadow-sm);
}

.settings-nav-item.active {
  border-color: var(--fcb-red);
  background: linear-gradient(135deg, var(--white) 0%, var(--fcb-red-light) 100%);
  box-shadow: 0 0 0 3px rgba(220, 38, 38, 0.1);
}

.nav-item-icon {
  width: 44px;
  height: 44px;
  border-radius: var(--radius-lg);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  background: var(--gray-100);
  transition: all var(--transition-fast);
}

.nav-item-icon svg {
  width: 22px;
  height: 22px;
  color: var(--gray-500);
}

.settings-nav-item.active .nav-item-icon {
  background: var(--fcb-red);
}

.settings-nav-item.active .nav-item-icon svg {
  color: var(--white);
}

.nav-item-content {
  flex: 1;
  min-width: 0;
}

.nav-item-title {
  display: block;
  font-size: var(--font-size-base);
  font-weight: 600;
  color: var(--gray-900);
}

.nav-item-description {
  display: block;
  font-size: var(--font-size-xs);
  color: var(--gray-500);
  margin-top: 2px;
}

.nav-item-arrow {
  width: 20px;
  height: 20px;
  color: var(--gray-400);
  flex-shrink: 0;
  opacity: 0;
  transform: translateX(-4px);
  transition: all var(--transition-fast);
}

.settings-nav-item.active .nav-item-arrow {
  opacity: 1;
  transform: translateX(0);
  color: var(--fcb-red);
}

/* Settings Content */
.settings-content {
  min-width: 0;
}

/* Global Messages */
.global-message {
  display: flex;
  align-items: center;
  gap: var(--spacing-3);
  padding: var(--spacing-4);
  border-radius: var(--radius-xl);
  margin-bottom: var(--spacing-4);
}

.global-message.success {
  background: var(--success-light);
  color: var(--success-dark);
}

.global-message.error {
  background: var(--error-light);
  color: var(--error-dark);
}

.message-icon {
  width: 20px;
  height: 20px;
  flex-shrink: 0;
}

.message-close {
  margin-left: auto;
  padding: var(--spacing-1);
  background: transparent;
  border: none;
  cursor: pointer;
  opacity: 0.6;
  transition: opacity var(--transition-fast);
}

.message-close:hover {
  opacity: 1;
}

.message-close svg {
  width: 16px;
  height: 16px;
}

/* Section Panel */
.section-panel {
  animation: fadeIn 0.3s ease;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(8px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.panel-header {
  margin-bottom: var(--spacing-5);
}

.panel-title {
  font-size: var(--font-size-xl);
  font-weight: 700;
  color: var(--gray-900);
  margin-bottom: var(--spacing-1);
}

.panel-description {
  font-size: var(--font-size-sm);
  color: var(--gray-500);
}

/* Panel Grid */
.panel-grid {
  display: grid;
  grid-template-columns: 360px 1fr;
  gap: var(--spacing-5);
}

/* Panel Cards */
.panel-card {
  background: var(--white);
  border-radius: var(--radius-xl);
  border: 1px solid var(--gray-200);
  overflow: hidden;
}

.panel-card.form-card {
  padding: var(--spacing-5);
  height: fit-content;
}

.panel-card.list-card {
  padding: var(--spacing-5);
}

.card-header-inline {
  display: flex;
  align-items: center;
  gap: var(--spacing-3);
  margin-bottom: var(--spacing-5);
}

.card-header-inline h3 {
  font-size: var(--font-size-lg);
  font-weight: 600;
  color: var(--gray-900);
}

.card-icon {
  width: 40px;
  height: 40px;
  border-radius: var(--radius-lg);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.card-icon svg {
  width: 20px;
  height: 20px;
}

.card-icon.primary {
  background: var(--fcb-red-light);
  color: var(--fcb-red);
}

.card-icon.success {
  background: var(--success-light);
  color: var(--success);
}

.card-icon.info {
  background: #EFF6FF;
  color: #2563EB;
}

.card-icon.warning {
  background: #FFFBEB;
  color: #D97706;
}

.card-count {
  margin-left: auto;
  padding: var(--spacing-1) var(--spacing-3);
  font-size: var(--font-size-sm);
  font-weight: 600;
  color: var(--gray-600);
  background: var(--gray-100);
  border-radius: var(--radius-full);
}

/* Compact Form */
.compact-form {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-4);
}

.form-field {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-2);
}

.form-field label {
  font-size: var(--font-size-sm);
  font-weight: 500;
  color: var(--gray-700);
}

.form-field input,
.form-field select {
  width: 100%;
  box-sizing: border-box;
  padding: var(--spacing-3);
  font-size: var(--font-size-sm);
  color: var(--gray-900);
  background: var(--gray-50);
  border: 1px solid var(--gray-200);
  border-radius: var(--radius-lg);
  transition: all var(--transition-fast);
}

.form-field input:focus,
.form-field select:focus {
  outline: none;
  background: var(--white);
  border-color: var(--fcb-red);
  box-shadow: 0 0 0 3px rgba(220, 38, 38, 0.1);
}

.form-field input::placeholder {
  color: var(--gray-400);
}

.form-row-2 {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--spacing-3);
}

.form-row-3 {
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  gap: var(--spacing-3);
}

.input-with-icon {
  position: relative;
}

.input-with-icon svg {
  position: absolute;
  left: var(--spacing-3);
  top: 50%;
  transform: translateY(-50%);
  width: 18px;
  height: 18px;
  color: var(--gray-400);
  pointer-events: none;
}

.input-with-icon input {
  padding-left: calc(var(--spacing-3) + 18px + var(--spacing-2));
}

.input-with-prefix {
  position: relative;
}

.input-prefix {
  position: absolute;
  left: var(--spacing-3);
  top: 50%;
  transform: translateY(-50%);
  font-size: var(--font-size-sm);
  font-weight: 500;
  color: var(--gray-500);
}

.input-with-prefix input {
  padding-left: calc(var(--spacing-3) + 12px);
}

/* Role Selector */
.role-selector {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--spacing-2);
}

.role-option {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: var(--spacing-2);
  padding: var(--spacing-3);
  font-size: var(--font-size-sm);
  font-weight: 500;
  color: var(--gray-600);
  background: var(--gray-50);
  border: 2px solid var(--gray-200);
  border-radius: var(--radius-lg);
  cursor: pointer;
  transition: all var(--transition-fast);
}

.role-option svg {
  width: 18px;
  height: 18px;
}

.role-option:hover {
  border-color: var(--gray-300);
}

.role-option.active {
  color: var(--fcb-red);
  background: var(--fcb-red-light);
  border-color: var(--fcb-red);
}

.role-option.admin.active {
  color: var(--white);
  background: var(--fcb-red);
}

/* Submit Button */
.submit-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: var(--spacing-2);
  padding: var(--spacing-3) var(--spacing-5);
  font-size: var(--font-size-sm);
  font-weight: 600;
  color: var(--white);
  background: linear-gradient(135deg, var(--fcb-red) 0%, var(--fcb-red-dark) 100%);
  border: none;
  border-radius: var(--radius-lg);
  cursor: pointer;
  transition: all var(--transition-normal);
}

.submit-btn:hover:not(:disabled) {
  transform: translateY(-1px);
  box-shadow: 0 8px 20px rgba(220, 38, 38, 0.35);
}

.submit-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.submit-btn svg {
  width: 18px;
  height: 18px;
}

/* Spinner */
.spinner {
  width: 18px;
  height: 18px;
  animation: spin 1s linear infinite;
}

.spinner circle {
  stroke-dasharray: 50;
  stroke-dashoffset: 20;
  stroke-linecap: round;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

/* Loading State Compact */
.loading-state-compact {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: var(--spacing-3);
  padding: var(--spacing-8);
  color: var(--gray-500);
}

.loading-state-compact .spinner {
  color: var(--fcb-red);
}

/* Empty State Compact */
.empty-state-compact {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: var(--spacing-8);
  text-align: center;
}

.empty-state-compact svg {
  width: 48px;
  height: 48px;
  color: var(--gray-300);
  margin-bottom: var(--spacing-3);
}

.empty-state-compact p {
  font-size: var(--font-size-sm);
  color: var(--gray-500);
}

/* Users Grid */
.users-grid {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-3);
}

.user-card {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: var(--spacing-3);
  background: var(--gray-50);
  border-radius: var(--radius-lg);
  transition: all var(--transition-fast);
}

.user-card:hover {
  background: var(--gray-100);
}

.user-card-main {
  display: flex;
  align-items: center;
  gap: var(--spacing-3);
}

.user-card-avatar {
  width: 40px;
  height: 40px;
  background: linear-gradient(135deg, var(--gray-300) 0%, var(--gray-400) 100%);
  color: var(--white);
  border-radius: var(--radius-lg);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: var(--font-size-base);
  font-weight: 600;
  flex-shrink: 0;
}

.user-card-avatar.admin {
  background: linear-gradient(135deg, var(--fcb-red) 0%, var(--fcb-red-dark) 100%);
}

.user-card-info {
  display: flex;
  flex-direction: column;
}

.user-card-email {
  font-size: var(--font-size-sm);
  font-weight: 500;
  color: var(--gray-900);
}

.user-card-meta {
  margin-top: 2px;
}

.user-role-tag {
  display: inline-block;
  padding: 2px 8px;
  font-size: 11px;
  font-weight: 600;
  border-radius: var(--radius-sm);
}

.user-role-tag.user {
  color: var(--gray-600);
  background: var(--gray-200);
}

.user-role-tag.admin {
  color: var(--fcb-red);
  background: var(--fcb-red-light);
}

.user-card-actions {
  display: flex;
  gap: var(--spacing-1);
}

.icon-btn {
  width: 32px;
  height: 32px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: transparent;
  border: none;
  border-radius: var(--radius-md);
  cursor: pointer;
  color: var(--gray-500);
  transition: all var(--transition-fast);
}

.icon-btn:hover {
  background: var(--white);
  color: var(--gray-700);
}

.icon-btn.danger:hover {
  background: var(--error-light);
  color: var(--error);
}

.icon-btn:disabled {
  opacity: 0.3;
  cursor: not-allowed;
}

.icon-btn svg {
  width: 16px;
  height: 16px;
}

/* Config List */
.config-list {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-3);
}

.config-item {
  padding: var(--spacing-4);
  background: var(--gray-50);
  border-radius: var(--radius-lg);
  border: 2px solid transparent;
  transition: all var(--transition-fast);
}

.config-item.editing {
  background: var(--white);
  border-color: var(--fcb-red);
  box-shadow: 0 0 0 3px rgba(220, 38, 38, 0.1);
}

.config-item-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: var(--spacing-2);
}

.config-item-title {
  display: flex;
  align-items: center;
  gap: var(--spacing-2);
}

.config-name {
  font-size: var(--font-size-base);
  font-weight: 600;
  color: var(--gray-900);
}

.config-code {
  padding: 2px 8px;
  font-size: 11px;
  font-weight: 600;
  color: var(--gray-600);
  background: var(--white);
  border-radius: var(--radius-sm);
}

.config-status {
  padding: 2px 8px;
  font-size: 11px;
  font-weight: 600;
  color: var(--gray-500);
  background: var(--gray-200);
  border-radius: var(--radius-sm);
}

.config-status.active {
  color: var(--success-dark);
  background: var(--success-light);
}

.config-item-meta {
  display: flex;
  flex-wrap: wrap;
  gap: var(--spacing-4);
  font-size: var(--font-size-xs);
  color: var(--gray-500);
}

.config-item-meta strong {
  color: var(--gray-600);
}

.config-item-actions {
  display: flex;
  gap: var(--spacing-2);
}

.text-btn {
  padding: var(--spacing-2) var(--spacing-3);
  font-size: var(--font-size-xs);
  font-weight: 600;
  color: var(--gray-600);
  background: transparent;
  border: none;
  border-radius: var(--radius-md);
  cursor: pointer;
  transition: all var(--transition-fast);
}

.text-btn:hover {
  background: var(--gray-200);
}

.text-btn.warning {
  color: #D97706;
}

.text-btn.warning:hover {
  background: #FEF3C7;
}

.text-btn.success {
  color: var(--success);
}

.text-btn.success:hover {
  background: var(--success-light);
}

.text-btn.small {
  padding: var(--spacing-1) var(--spacing-2);
}

/* Inline Edit Form */
.inline-edit-form {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-3);
}

.inline-edit-actions {
  display: flex;
  gap: var(--spacing-2);
  justify-content: flex-end;
}

.small-btn {
  padding: var(--spacing-2) var(--spacing-4);
  font-size: var(--font-size-sm);
  font-weight: 600;
  color: var(--gray-600);
  background: var(--gray-100);
  border: none;
  border-radius: var(--radius-md);
  cursor: pointer;
  transition: all var(--transition-fast);
}

.small-btn:hover {
  background: var(--gray-200);
}

.small-btn.primary {
  color: var(--white);
  background: var(--fcb-red);
}

.small-btn.primary:hover {
  background: var(--fcb-red-dark);
}

/* Pricing Rules List */
.pricing-rules-list {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-3);
}

.pricing-rule-card {
  padding: var(--spacing-4);
  background: var(--gray-50);
  border-radius: var(--radius-lg);
}

.pricing-rule-header {
  display: flex;
  align-items: center;
  gap: var(--spacing-2);
  margin-bottom: var(--spacing-3);
}

.pricing-rule-label {
  font-size: var(--font-size-base);
  font-weight: 600;
  color: var(--gray-900);
}

.pricing-rule-list {
  padding: 2px 8px;
  font-size: 11px;
  font-weight: 600;
  color: #2563EB;
  background: #EFF6FF;
  border-radius: var(--radius-sm);
}

.pricing-rule-values {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--spacing-3);
  margin-bottom: var(--spacing-3);
}

.pricing-value {
  padding: var(--spacing-3);
  background: var(--white);
  border-radius: var(--radius-md);
  text-align: center;
}

.pricing-value-label {
  display: block;
  font-size: 11px;
  color: var(--gray-500);
  margin-bottom: var(--spacing-1);
}

.pricing-value-amount {
  font-size: var(--font-size-lg);
  font-weight: 700;
  color: var(--gray-900);
}

.pricing-rule-footer {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.pricing-rule-code {
  font-size: var(--font-size-xs);
  color: var(--gray-500);
}

/* Modal */
.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 100;
  backdrop-filter: blur(4px);
}

.modal-content {
  background: var(--white);
  border-radius: var(--radius-2xl);
  padding: var(--spacing-8);
  max-width: 400px;
  width: 90%;
  text-align: center;
  box-shadow: var(--shadow-2xl);
}

.modal-icon {
  width: 56px;
  height: 56px;
  margin: 0 auto var(--spacing-4);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
}

.modal-icon.danger {
  background: var(--error-light);
}

.modal-icon svg {
  width: 28px;
  height: 28px;
  color: var(--error);
}

.modal-title {
  font-size: var(--font-size-xl);
  font-weight: 700;
  color: var(--gray-900);
  margin-bottom: var(--spacing-2);
}

.modal-text {
  font-size: var(--font-size-sm);
  color: var(--gray-500);
  line-height: 1.6;
  margin-bottom: var(--spacing-6);
}

.modal-actions {
  display: flex;
  gap: var(--spacing-3);
  justify-content: center;
}

.modal-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: var(--spacing-2);
  padding: var(--spacing-3) var(--spacing-5);
  font-size: var(--font-size-sm);
  font-weight: 600;
  border: none;
  border-radius: var(--radius-lg);
  cursor: pointer;
  transition: all var(--transition-fast);
}

.modal-btn.secondary {
  color: var(--gray-700);
  background: var(--gray-100);
}

.modal-btn.secondary:hover {
  background: var(--gray-200);
}

.modal-btn.danger {
  color: var(--white);
  background: linear-gradient(135deg, var(--error) 0%, var(--error-dark) 100%);
}

.modal-btn.danger:hover {
  box-shadow: 0 4px 12px rgba(239, 68, 68, 0.3);
}

.modal-btn svg {
  width: 16px;
  height: 16px;
}

/* Transitions */
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.2s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

.slide-down-enter-active,
.slide-down-leave-active {
  transition: all 0.3s ease;
}

.slide-down-enter-from,
.slide-down-leave-to {
  opacity: 0;
  transform: translateY(-10px);
}

.list-enter-active,
.list-leave-active {
  transition: all 0.3s ease;
}

.list-enter-from {
  opacity: 0;
  transform: translateY(-10px);
}

.list-leave-to {
  opacity: 0;
  transform: translateY(10px);
}

.modal-enter-active,
.modal-leave-active {
  transition: all 0.3s ease;
}

.modal-enter-from,
.modal-leave-to {
  opacity: 0;
}

.modal-enter-from .modal-content,
.modal-leave-to .modal-content {
  transform: scale(0.9) translateY(20px);
}

/* Responsive */
@media (max-width: 1200px) {
  .quick-stats {
    grid-template-columns: repeat(2, 1fr);
  }

  .settings-layout {
    grid-template-columns: 240px 1fr;
  }

  .panel-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 900px) {
  .settings-layout {
    grid-template-columns: 1fr;
  }

  .settings-nav {
    flex-direction: row;
    overflow-x: auto;
    position: static;
    gap: var(--spacing-2);
    padding-bottom: var(--spacing-2);
  }

  .settings-nav-item {
    flex-direction: column;
    min-width: 120px;
    text-align: center;
  }

  .nav-item-content {
    display: none;
  }

  .nav-item-arrow {
    display: none;
  }

  .settings-nav-item::after {
    content: attr(data-title);
    font-size: var(--font-size-sm);
    font-weight: 500;
    color: var(--gray-700);
  }
}

@media (max-width: 640px) {
  .quick-stats {
    grid-template-columns: 1fr 1fr;
  }

  .form-row-2,
  .form-row-3 {
    grid-template-columns: 1fr;
  }
}


</style>
