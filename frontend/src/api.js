import axios from 'axios'

function getCookie(name) {
  const match = document.cookie.match(new RegExp('(^|; )' + name + '=([^;]*)'))
  return match ? decodeURIComponent(match[2]) : null
}

const api = axios.create({
  baseURL: 'http://localhost:8000/api',
  withCredentials: true,
})

api.interceptors.request.use((config) => {
  const token = getCookie('csrftoken')
  if (token) config.headers['X-CSRFToken'] = token
  return config
})

export const ensureCsrf = () => api.get('/auth/csrf/')
export default api