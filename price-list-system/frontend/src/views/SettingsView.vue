<template>
  <div class="page">
    <div class="dashboard-container">
      <div class="card dashboard-card">
        <div class="section-header">
          <h2>Configuración de usuarios</h2>
          <p>Solo administradores pueden acceder a esta sección.</p>
        </div>

        <form class="form" @submit.prevent="handleCreateUser">
          <div class="form-group">
            <label>Email</label>
            <input v-model="newUser.email" type="email" required />
          </div>

          <div class="form-group">
            <label>Contraseña temporal</label>
            <input v-model="newUser.password" type="password" required />
          </div>

          <div class="form-group">
            <label>Rol</label>
            <select v-model="newUser.role">
              <option value="user">user</option>
              <option value="admin">admin</option>
            </select>
          </div>

          <button class="primary-btn" type="submit">Crear usuario</button>
        </form>

        <div v-if="message" class="message-box info-box">
          {{ message }}
        </div>

        <div v-if="errorMessage" class="message-box error-box">
          {{ errorMessage }}
        </div>
      </div>

      <div class="card dashboard-card">
        <div class="section-header">
          <h2>Usuarios registrados</h2>
        </div>

        <div v-if="users.length">
          <div v-for="user in users" :key="user.uid" class="history-item">
            <div class="history-item-main">
              <div class="history-top-row">
                <span class="history-list-name">{{ user.email }}</span>
                <span class="history-status">{{ user.role }}</span>
              </div>
              <div class="history-meta">
                <span>{{ user.uid }}</span>
              </div>
            </div>

            <div style="display:flex; gap:8px;">
              <button class="secondary-btn" @click="handleChangeRole(user)">
                Cambiar rol
              </button>
              <button class="secondary-btn" @click="handleDeleteUser(user.uid)">
                Eliminar
              </button>
            </div>
          </div>
        </div>

        <div v-else class="empty-state">
          No hay usuarios cargados.
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import {
  fetchAdminUsers,
  createAdminUser,
  deleteAdminUser,
  updateAdminUserRole,
} from '../services/apiService'

const users = ref([])
const message = ref('')
const errorMessage = ref('')

const newUser = ref({
  email: '',
  password: '',
  role: 'user',
})

const loadUsers = async () => {
  errorMessage.value = ''
  try {
    const data = await fetchAdminUsers()
    users.value = data.users || []
  } catch (error) {
    errorMessage.value = error.message || 'No se pudieron cargar los usuarios'
  }
}

const handleCreateUser = async () => {
  message.value = ''
  errorMessage.value = ''

  try {
    await createAdminUser(newUser.value)
    message.value = 'Usuario creado correctamente'
    newUser.value = { email: '', password: '', role: 'user' }
    await loadUsers()
  } catch (error) {
    errorMessage.value = error.message || 'No se pudo crear el usuario'
  }
}

const handleDeleteUser = async (uid) => {
  message.value = ''
  errorMessage.value = ''

  try {
    await deleteAdminUser(uid)
    message.value = 'Usuario eliminado correctamente'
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

onMounted(() => {
  loadUsers()
})
</script>