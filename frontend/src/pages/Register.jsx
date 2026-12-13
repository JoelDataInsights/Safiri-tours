import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../auth'
import PageHeader from '../components/PageHeader'

export default function Register() {
  const { register } = useAuth()
  const navigate = useNavigate()
  const [form, setForm] = useState({ username: '', email: '', password: '' })
  const [errors, setErrors] = useState({})

  const submit = async (e) => {
    e.preventDefault()
    setErrors({})
    try {
      await register(form)
      navigate('/dashboard')
    } catch (err) {
      setErrors(err.response?.data || { detail: 'Registration failed' })
    }
  }

  const field = (name, type = 'text', placeholder = name) => (
    <div className="mb-3">
      <input className="form-control" type={type} placeholder={placeholder} value={form[name]}
             onChange={(e) => setForm({ ...form, [name]: e.target.value })} />
      {errors[name] && <p className="text-danger small mb-0">{String(errors[name])}</p>}
    </div>
  )

  return (
    <>
      <PageHeader title="Register" />
      <div className="container py-5">
        <div className="row justify-content-center">
          <div className="col-lg-5">
            <form className="card p-4 shadow-sm" onSubmit={submit}>
              {errors.detail && <p className="text-danger small">{errors.detail}</p>}
              {errors.non_field_errors && <p className="text-danger small">{String(errors.non_field_errors)}</p>}
              {field('username', 'text', 'Username')}
              {field('email', 'email', 'Email')}
              {field('password', 'password', 'Password')}
              <button className="btn btn-primary w-100 py-3" type="submit">Create account</button>
              <p className="mt-3 mb-0 text-center">Already registered? <Link to="/login">Log in</Link></p>
            </form>
          </div>
        </div>
      </div>
    </>
  )
}