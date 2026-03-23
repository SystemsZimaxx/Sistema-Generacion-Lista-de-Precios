<template>
  <div class="login-page">
    <!-- Background with blurred logo -->
    <div class="background-image"></div>
    <div class="background-overlay"></div>

    <!-- Login Modal -->
    <div class="login-modal">
      <div class="modal-content">
        <!-- Logo -->
        <div class="logo-container">
          <img 
            src="https://hebbkx1anhila5yf.public.blob.vercel-storage.com/FCBLOGO-hF3o6TqX7U4Fj62xDXKkFB4FZVwtjj.png" 
            alt="FCB Logo"
            class="logo-image"
          />
        </div>

        <!-- Header -->
        <div class="form-header">
          <h1 class="form-title">Sistema de Listas de Precios</h1>
          <p class="form-subtitle">Inicia sesion para continuar</p>
        </div>

        <!-- Form -->
        <form class="login-form" @submit.prevent="handleLogin">
          <div class="input-group">
            <label for="email" class="input-label">Correo electronico</label>
            <div class="input-wrapper">
              <svg class="input-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path>
                <polyline points="22,6 12,13 2,6"></polyline>
              </svg>
              <input
                id="email"
                v-model="email"
                type="email"
                class="form-input"
                placeholder="tu@empresa.com"
                required
              />
            </div>
          </div>

          <div class="input-group">
            <label for="password" class="input-label">Contrasena</label>
            <div class="input-wrapper">
              <svg class="input-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect>
                <path d="M7 11V7a5 5 0 0 1 10 0v4"></path>
              </svg>
              <input
                id="password"
                v-model="password"
                type="password"
                class="form-input"
                placeholder="Ingresa tu contrasena"
                required
              />
            </div>
          </div>

          <button type="submit" class="submit-btn" :disabled="isLoading">
            <span v-if="isLoading" class="btn-loading">
              <svg class="spinner" viewBox="0 0 24 24">
                <circle class="spinner-circle" cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="3"></circle>
              </svg>
              Iniciando sesion...
            </span>
            <span v-else>Iniciar sesion</span>
          </button>
        </form>

        <!-- Error Alert -->
        <div v-if="errorMessage" class="error-alert">
          <svg class="alert-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <circle cx="12" cy="12" r="10"></circle>
            <line x1="12" y1="8" x2="12" y2="12"></line>
            <line x1="12" y1="16" x2="12.01" y2="16"></line>
          </svg>
          <span>{{ errorMessage }}</span>
        </div>

        <!-- Footer -->
        <p class="footer-text">
          © 2024 FCB Sistema de Listas de Precios
        </p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { loginWithEmail } from '../services/authService'

const router = useRouter()

const email = ref('')
const password = ref('')
const isLoading = ref(false)
const errorMessage = ref('')

const handleLogin = async () => {
  errorMessage.value = ''
  isLoading.value = true

  try {
    await loginWithEmail(email.value, password.value)
    router.push('/dashboard')
  } catch (error) {
    errorMessage.value = 'Correo o contrasena incorrectos. Por favor, intenta de nuevo.'
  } finally {
    isLoading.value = false
  }
}
</script>

<style scoped>
.login-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 1rem;
  position: relative;
  overflow: hidden;
}

/* Background with blurred logo */
.background-image {
  position: absolute;
  inset: 0;
  background-image: url('https://hebbkx1anhila5yf.public.blob.vercel-storage.com/FCBLOGO-hF3o6TqX7U4Fj62xDXKkFB4FZVwtjj.png');
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
  filter: blur(20px);
  transform: scale(1.1);
}

.background-overlay {
  position: absolute;
  inset: 0;
  background: rgba(255, 255, 255, 0.4);
}

/* Login Modal */
.login-modal {
  position: relative;
  z-index: 10;
  width: 100%;
  max-width: 420px;
}

.modal-content {
  background: #FFFFFF;
  border-radius: 24px;
  padding: 2.5rem;
  box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
}

/* Logo */
.logo-container {
  display: flex;
  justify-content: center;
  margin-bottom: 1.5rem;
}

.logo-image {
  width: 120px;
  height: 120px;
  object-fit: contain;
  border-radius: 16px;
}

/* Header */
.form-header {
  text-align: center;
  margin-bottom: 2rem;
}

.form-title {
  font-size: 1.5rem;
  font-weight: 700;
  color: #1F2937;
  margin-bottom: 0.5rem;
  letter-spacing: -0.025em;
}

.form-subtitle {
  font-size: 0.9375rem;
  color: #6B7280;
}

/* Form Styles */
.login-form {
  display: flex;
  flex-direction: column;
  gap: 1.25rem;
}

.input-group {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.input-label {
  font-size: 0.875rem;
  font-weight: 500;
  color: #374151;
}

.input-wrapper {
  position: relative;
}

.input-icon {
  position: absolute;
  left: 14px;
  top: 50%;
  transform: translateY(-50%);
  width: 20px;
  height: 20px;
  color: #9CA3AF;
  pointer-events: none;
}

.form-input {
  width: 100%;
  padding: 0.875rem 0.875rem 0.875rem 2.75rem;
  font-size: 0.9375rem;
  border: 2px solid #E5E7EB;
  border-radius: 12px;
  background: #F9FAFB;
  color: #1F2937;
  transition: all 0.2s ease;
  outline: none;
}

.form-input::placeholder {
  color: #9CA3AF;
}

.form-input:focus {
  border-color: #DC2626;
  background: #FFFFFF;
  box-shadow: 0 0 0 4px rgba(220, 38, 38, 0.1);
}

/* Submit Button */
.submit-btn {
  width: 100%;
  padding: 0.875rem 1.5rem;
  font-size: 1rem;
  font-weight: 600;
  color: #FFFFFF;
  background: linear-gradient(135deg, #DC2626 0%, #B91C1C 100%);
  border: none;
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.2s ease;
  margin-top: 0.5rem;
}

.submit-btn:hover:not(:disabled) {
  transform: translateY(-1px);
  box-shadow: 0 8px 20px rgba(220, 38, 38, 0.35);
}

.submit-btn:active:not(:disabled) {
  transform: translateY(0);
}

.submit-btn:disabled {
  opacity: 0.7;
  cursor: not-allowed;
}

.btn-loading {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
}

.spinner {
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

/* Error Alert */
.error-alert {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 1rem;
  margin-top: 1.25rem;
  background: #FEE2E2;
  border: 1px solid #FECACA;
  border-radius: 12px;
  color: #991B1B;
  font-size: 0.875rem;
}

.alert-icon {
  width: 20px;
  height: 20px;
  flex-shrink: 0;
}

/* Footer */
.footer-text {
  margin-top: 1.5rem;
  font-size: 0.8125rem;
  color: #9CA3AF;
  text-align: center;
}

/* Responsive Design */
@media (max-width: 480px) {
  .modal-content {
    padding: 1.5rem;
    border-radius: 20px;
  }

  .logo-image {
    width: 100px;
    height: 100px;
  }

  .form-title {
    font-size: 1.25rem;
  }
}
</style>
