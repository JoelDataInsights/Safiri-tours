import { useEffect, useState } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import api from '../api'
import PageHeader from '../components/PageHeader'

export default function Booking() {
  const [params] = useSearchParams()
  const [packages, setPackages] = useState([])
  const [form, setForm] = useState({
    package: params.get('package') || '', name: '', email: '',
    travel_date: '', destination: '', persons: 1, message: '',
  })
  const [errors, setErrors] = useState({})
  const [done, setDone] = useState(false)

  useEffect(() => {
    api.get('/packages/').then((res) => setPackages(res.data.results ?? res.data))
  }, [])

  const set = (name) => (e) => setForm({ ...form, [name]: e.target.value })
  const err = (name) => errors[name] && <p className="text-danger small mb-0">{String(errors[name])}</p>

  const submit = async (e) => {
    e.preventDefault()
    setErrors({})
    try {
      await api.post('/bookings/', { ...form, package: form.package || null })
      setDone(true)
    } catch (e2) {
      setErrors(e2.response?.data || { detail: 'Could not submit booking' })
    }
  }

  if (done) {
    return (
      <>
        <PageHeader title="Booking" />
        <div className="container py-5 text-center">
          <p className="text-success fs-5">Booking received. We will confirm it shortly, and you can then pay from your dashboard.</p>
          <Link className="btn btn-primary rounded-pill py-2 px-4" to="/dashboard">Go to dashboard</Link>
        </div>
      </>
    )
  }

  return (
    <>
      <PageHeader title="Online Booking" />
      <div className="container py-5">
        <div className="row justify-content-center">
          <div className="col-lg-6">
            <form className="card p-4 shadow-sm" onSubmit={submit}>
              {errors.detail && <p className="text-danger small">{String(errors.detail)}</p>}
              <div className="mb-3">
                <select className="form-select" value={form.package} onChange={set('package')}>
                  <option value="">Custom trip (no package)</option>
                  {packages.map((p) => <option key={p.id} value={p.id}>{p.title}</option>)}
                </select>
                {err('package')}
              </div>
              <div className="mb-3"><input className="form-control" placeholder="Your name" value={form.name} onChange={set('name')} />{err('name')}</div>
              <div className="mb-3"><input className="form-control" type="email" placeholder="Email" value={form.email} onChange={set('email')} />{err('email')}</div>
              <div className="mb-3"><input className="form-control" type="date" value={form.travel_date} onChange={set('travel_date')} />{err('travel_date')}</div>
              <div className="mb-3"><input className="form-control" placeholder="Destination (if no package)" value={form.destination} onChange={set('destination')} />{err('destination')}</div>
              <div className="mb-3"><input className="form-control" type="number" min="1" value={form.persons} onChange={set('persons')} />{err('persons')}</div>
              <div className="mb-3"><textarea className="form-control" rows="4" placeholder="Special request" value={form.message} onChange={set('message')} /></div>
              <button className="btn btn-primary w-100 py-3" type="submit">Book now</button>
            </form>
          </div>
        </div>
      </div>
    </>
  )
}