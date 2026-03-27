import { getIdToken } from './authService'

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000'

const fetchWithTimeout = async (url, options = {}, timeoutMs = 15000) => {
  const controller = new AbortController()
  const timeoutId = setTimeout(() => controller.abort(), timeoutMs)

  try {
    return await fetch(url, { ...options, signal: controller.signal })
  } finally {
    clearTimeout(timeoutId)
  }
}

const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms))

const fetchWithRetry = async (
  url,
  options = {},
  {
    timeoutMs = 30000,
    retries = 1,
    retryDelayMs = 1500,
    retryOnStatuses = [502, 503, 504],
  } = {}
) => {
  let lastError = null

  for (let attempt = 0; attempt <= retries; attempt++) {
    try {
      const response = await fetchWithTimeout(url, options, timeoutMs)

      if (retryOnStatuses.includes(response.status) && attempt < retries) {
        await sleep(retryDelayMs)
        continue
      }

      return response
    } catch (err) {
      lastError = err

      // Network/CORS failures and aborts show up as a rejected fetch.
      const isRetryableError = err?.name === 'AbortError' || err instanceof TypeError

      if (isRetryableError && attempt < retries) {
        await sleep(retryDelayMs)
        continue
      }

      throw err
    }
  }

  throw lastError || new Error('Request failed')
}

export async function fetchLists() {
  const token = await getIdToken()

  const response = await fetch(`${API_BASE_URL}/lists`, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })

  const data = await response.json().catch(() => ({}))

  if (!response.ok) {
    throw new Error(data.detail || 'No se pudieron cargar las listas')
  }

  return data
}

export async function generateList(listName, orderSizeCode) {
  const token = await getIdToken()

  const response = await fetchWithRetry(
    `${API_BASE_URL}/generate-list`,
    {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify({
      list_name: listName,
      order_size_code: orderSizeCode,
    }),
    },
    {
      // This endpoint can legitimately take a while (SellerCloud + Excel generation).
      // Keep it comfortably above typical cold-start + processing time.
      timeoutMs: 180000,
      retries: 1,
      retryDelayMs: 1500,
    }
  )

  const rawText = await response.text()

  let data = null
  if (rawText) {
    try {
      data = JSON.parse(rawText)
    } catch {
      // Non-JSON error pages (e.g. proxies) can happen on cold start.
      // If the request reached the backend and still isn't JSON, surface a readable message.
      if (!response.ok) {
        throw new Error('No se pudo generar la lista (respuesta no válida del servidor)')
      }
      throw new Error('Respuesta no válida del backend')
    }
  }

  if (!response.ok) {
    throw new Error(data?.detail || 'No se pudo generar la lista')
  }

  return data
}

export async function downloadGeneratedXlsx(fileName) {
  if (!fileName) {
    throw new Error('Nombre de archivo inválido')
  }

  const token = await getIdToken()

  const response = await fetchWithTimeout(`${API_BASE_URL}/download/${encodeURIComponent(fileName)}`, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  }, 60000)

  if (!response.ok) {
    const raw = await response.text().catch(() => '')
    throw new Error(raw || 'No se pudo descargar el archivo')
  }

  return await response.blob()
}

export async function fetchCurrentUser(options = {}) {
  const token = await getIdToken(Boolean(options.forceRefresh))

  const response = await fetchWithTimeout(`${API_BASE_URL}/me`, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.detail || 'No se pudo cargar el usuario actual')
  }

  return data
}

export async function fetchAdminUsers() {
  const token = await getIdToken()

  const response = await fetchWithTimeout(`${API_BASE_URL}/admin/users`, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.detail || 'No se pudieron cargar los usuarios')
  }

  return data
}

export async function createAdminUser(payload) {
  const token = await getIdToken()

  const response = await fetchWithTimeout(`${API_BASE_URL}/admin/users`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify(payload),
  })

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.detail || 'No se pudo crear el usuario')
  }

  return data
}

export async function deleteAdminUser(uid) {
  const token = await getIdToken()

  const response = await fetchWithTimeout(`${API_BASE_URL}/admin/users/${uid}`, {
    method: 'DELETE',
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.detail || 'No se pudo eliminar el usuario')
  }

  return data
}

export async function updateAdminUserRole(uid, role) {
  const token = await getIdToken()

  const response = await fetchWithTimeout(`${API_BASE_URL}/admin/users/${uid}/role`, {
    method: 'PATCH',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify({ role }),
  })

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.detail || 'No se pudo actualizar el rol')
  }

  return data
}

export async function createAdminList(payload) {
  const token = await getIdToken()

  const response = await fetch(`${API_BASE_URL}/admin/lists`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify(payload),
  })

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.detail || 'No se pudo crear la lista')
  }

  return data
}

export async function createAdminPricingRule(payload) {
  const token = await getIdToken()

  const response = await fetch(`${API_BASE_URL}/admin/pricing-rules`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify(payload),
  })

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.detail || 'No se pudo crear la regla de pricing')
  }

  return data
}

export async function fetchAdminLists() {
  const token = await getIdToken()

  const response = await fetch(`${API_BASE_URL}/admin/lists`, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.detail || 'No se pudieron cargar las listas')
  }

  return data
}

export async function fetchAdminPricingRules() {
  const token = await getIdToken()

  const response = await fetch(`${API_BASE_URL}/admin/pricing-rules`, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.detail || 'No se pudieron cargar las reglas de pricing')
  }

  return data
}

export async function updateAdminList(code, payload) {
  const token = await getIdToken()

  const response = await fetch(`${API_BASE_URL}/admin/lists/${code}`, {
    method: 'PATCH',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify(payload),
  })

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.detail || 'No se pudo actualizar la lista')
  }

  return data
}

export async function updateAdminPricingRule(listCode, orderSizeCode, payload) {
  const token = await getIdToken()

  const response = await fetch(`${API_BASE_URL}/admin/pricing-rules/${listCode}/${orderSizeCode}`, {
    method: 'PATCH',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify(payload),
  })

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.detail || 'No se pudo actualizar la regla de pricing')
  }

  return data
}

export async function deleteAdminList(code) {
  const token = await getIdToken()

  const response = await fetch(`${API_BASE_URL}/admin/lists/${code}`, {
    method: 'DELETE',
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.detail || 'No se pudo eliminar la lista')
  }

  return data
}

export async function deleteAdminPricingRule(listCode, orderSizeCode) {
  const token = await getIdToken()

  const response = await fetch(`${API_BASE_URL}/admin/pricing-rules/${listCode}/${orderSizeCode}`, {
    method: 'DELETE',
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.detail || 'No se pudo eliminar la regla de pricing')
  }

  return data
}


export async function fetchSellerCloudViews() {
  const token = await getIdToken()
  const response = await fetch(`${API_BASE_URL}/admin/sellercloud-views`, {
    headers: {
      Authorization: `Bearer ${token}`
    }
  })
  const data = await response.json()
  if (!response.ok) {
    throw new Error(data.detail || 'Error fetching views')
  }
  return data
}
