import axios from 'axios'

const authClient = axios.create({
  baseURL: '/',
  withCredentials: true,
  headers: {
    Accept: 'application/json',
  },
})

export async function loginRequest(username: string, password: string) {
  await authClient.post(
    '/api/auth/login',
    new URLSearchParams({ username, password }),
  )
}

export async function logoutRequest() {
  await authClient.post('/api/auth/logout')
}
