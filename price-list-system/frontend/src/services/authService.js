import { signInWithEmailAndPassword, signOut, onAuthStateChanged } from 'firebase/auth'
import { auth } from '../firebase/config'

export async function loginWithEmail(email, password) {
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
  return new Promise((resolve) => {
    const unsubscribe = onAuthStateChanged(auth, () => {
      unsubscribe()
      resolve()
    })
  })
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