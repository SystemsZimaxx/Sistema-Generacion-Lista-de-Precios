import { initializeApp } from 'firebase/app'
import { getAuth, setPersistence, browserSessionPersistence } from 'firebase/auth'

const firebaseConfig = {
  apiKey: import.meta.env.VITE_FIREBASE_API_KEY,
  authDomain: import.meta.env.VITE_FIREBASE_AUTH_DOMAIN,
  projectId: import.meta.env.VITE_FIREBASE_PROJECT_ID,
  storageBucket: import.meta.env.VITE_FIREBASE_STORAGE_BUCKET,
  messagingSenderId: import.meta.env.VITE_FIREBASE_MESSAGING_SENDER_ID,
  appId: import.meta.env.VITE_FIREBASE_APP_ID,
}

const app = initializeApp(firebaseConfig)
const auth = getAuth(app)

function cleanupLegacyLocalAuthState() {
  if (typeof window === 'undefined') return

  try {
    const keysToRemove = []
    for (let index = 0; index < localStorage.length; index++) {
      const key = localStorage.key(index)
      if (!key) continue
      if (key.startsWith('firebase:authUser:') || key.startsWith('firebase:authEvent:')) {
        keysToRemove.push(key)
      }
    }

    for (const key of keysToRemove) {
      localStorage.removeItem(key)
    }
  } catch (err) {
    // Some browsers/environments can throw on storage access.
    console.warn('[auth] Failed to cleanup legacy local auth state', err)
  }
}

// Make auth session-only (closing the browser ends the session).
// This should be set before any sign-in occurs.
const authReady = setPersistence(auth, browserSessionPersistence)
  .then(() => cleanupLegacyLocalAuthState())
  .catch((err) => {
  // Don't hard-fail the app if persistence can't be set.
  console.warn('[auth] Failed to set session persistence', err)
})

export { app, auth, authReady }