import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../auth'
import PageHeader from '../components/PageHeader'

export default function Login() {
  const { login } = useAuth()
  const navigate = useNavigate()
  const [form, setForm] = useState({ username: '', password: '' })
  const [error, setError] = useState('')

  const submit = async (e) => {
    e.preventDefault()
    setError('')
    try {
      await login(form.username, form.password)
      navigate('/dashboard')
    } catch (err) {
      setError(err.response?.data?.detail || 'Login failed')
    }
  }

  return (
    <>
      <PageHeader title="Login" />
      <div className="container py-5">
        <div className="row justify-content-center">
          <div className="col-lg-5">
            <form className="card p-4 shadow-sm" onSubmit={submit}>
              {error && <p className="text-danger small">{error}</p>}
              <input className="form-control mb-3" placeholder="Username" value={form.username}
                     onChange={(e) => setForm({ ...form, username: e.target.value })} />
              <input className="form-control mb-3" type="password" placeholder="Password" value={form.password}
                     onChange={(e) => setForm({ ...form, password: e.target.value })} />
              <button className="btn btn-primary w-100 py-3" type="submit">Log in</button>
              <p className="mt-3 mb-0 text-center">No account? <Link to="/register">Register</Link></p>
            </form>
          </div>
        </div>
      </div>
    </>
  )
}