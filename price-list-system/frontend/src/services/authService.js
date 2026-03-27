import { signInWithEmailAndPassword, signOut, onAuthStateChanged } from 'firebase/auth'
import { auth, authReady } from '../firebase/config'

export async function loginWithEmail(email, password) {
  await authReady
  const userCredential = await signInWithEmailAndPassword(auth, email, password)
  return userCredential.user
}

export async function logoutUser() {
  await signOut(auth)
}

export function watchAuthState(callback) {
  return onAuthStateChanged(auth, callback)
}

export function waitForAuthInit() {
  return (async () => {
    await authReady
    return await new Promise((resolve) => {
      const unsubscribe = onAuthStateChanged(auth, () => {
        unsubscribe()
        resolve()
      })
    })
  })()
}

export function getCurrentUser() {
  return auth.currentUser
}

export async function getIdToken(forceRefresh = false) {
  const user = auth.currentUser

  if (!user) {
    throw new Error('No authenticated user')
  }

  return await user.getIdToken(forceRefresh)
}