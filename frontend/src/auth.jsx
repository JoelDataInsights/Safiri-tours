import { createContext, useContext, useEffect, useState } from 'react'
import api, { ensureCsrf } from './api'

const AuthContext = createContext(null)
export const useAuth = () => useContext(AuthContext)

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null)
  const [ready, setReady] = useState(false)

  useEffect(() => {
    ensureCsrf()
      .then(() => api.get('/auth/me/'))
      .then((res) => setUser(res.data))
      .finally(() => setReady(true))
  }, [])

  const login = async (username, password) => {
    const res = await api.post('/auth/login/', { username, password })
    setUser(res.data)
  }
  const register = async (data) => {
    const res = await api.post('/auth/register/', data)
    setUser(res.data)
  }
  const logout = async () => {
    await api.post('/auth/logout/')
    setUser(null)
  }

  return (
    <AuthContext.Provider value={{ user, ready, login, register, logout }}>
      {children}
    </AuthContext.Provider>
  )
}