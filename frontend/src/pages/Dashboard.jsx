import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import api from '../api'
import { useAuth } from '../auth'
import PageHeader from '../components/PageHeader'

const labels = {
  pending: ['Pending review', 'bg-warning text-dark'],
  awaiting_payment: ['Confirmed, awaiting payment', 'bg-info text-dark'],
  paid: ['Paid', 'bg-success'],
  cancelled: ['Cancelled', 'bg-secondary'],
}

export default function Dashboard() {
  const { user } = useAuth()
  const [bookings, setBookings] = useState([])
  const [error, setError] = useState('')

  const load = () =>
    api.get('/bookings/')
      .then((res) => setBookings(res.data.results ?? res.data))
      .catch(() => setError('Could not load bookings'))

  useEffect(() => { load() }, [])

  const cancel = async (id) => {
    if (!window.confirm('Cancel this booking?')) return
    try {
      await api.post(`/bookings/${id}/cancel/`)
      setError('')
      load()
    } catch (e) {
      setError(e.response?.data?.detail || 'Could not cancel')
    }
  }

  const total = bookings.length
  const confirmed = bookings.filter((b) => ['awaiting_payment', 'paid'].includes(b.status)).length
  const pending = bookings.filter((b) => b.status === 'pending').length

  return (
    <>
      <PageHeader title="My Dashboard" />
      <div className="container py-5">
        <div className="d-flex flex-wrap justify-content-between align-items-center mb-4">
          <h4 className="mb-0">Welcome back, {user?.username}</h4>
          <Link to="/booking" className="btn btn-primary rounded-pill py-2 px-4">Book another trip</Link>
        </div>

        <div className="row g-4 mb-4">
          <div className="col-md-4"><div className="card border-0 shadow-sm p-4 text-center"><h2 className="text-primary mb-1">{total}</h2><p className="mb-0">Total bookings</p></div></div>
          <div className="col-md-4"><div className="card border-0 shadow-sm p-4 text-center"><h2 className="text-success mb-1">{confirmed}</h2><p className="mb-0">Confirmed</p></div></div>
          <div className="col-md-4"><div className="card border-0 shadow-sm p-4 text-center"><h2 className="text-warning mb-1">{pending}</h2><p className="mb-0">Pending</p></div></div>
        </div>

        {error && <p className="text-danger">{error}</p>}

        <div className="card border-0 shadow-sm p-4">
          <div className="table-responsive">
            <table className="table align-middle mb-0">
              <thead><tr><th>Trip</th><th>Travel date</th><th>Persons</th><th>Status</th><th>Actions</th></tr></thead>
              <tbody>
                {bookings.map((b) => {
                  const [text, cls] = labels[b.status] || [b.status, 'bg-secondary']
                  return (
                    <tr key={b.id}>
                      <td>{b.package_title || b.destination}</td>
                      <td>{b.travel_date}</td>
                      <td>{b.persons}</td>
                      <td><span className={`badge ${cls}`}>{text}</span></td>
                      <td>
                        {b.status === 'awaiting_payment' && b.amount_due && (
                          <Link className="btn btn-sm btn-success me-2" to={`/pay/${b.id}`}>Pay now (KES {b.amount_due})</Link>
                        )}
                        {(b.status === 'pending' || b.status === 'awaiting_payment') && (
                          <button className="btn btn-sm btn-outline-danger" onClick={() => cancel(b.id)}>Cancel</button>
                        )}
                      </td>
                    </tr>
                  )
                })}
                {bookings.length === 0 && <tr><td colSpan="5">No bookings yet. <Link to="/booking">Plan your first safari</Link>.</td></tr>}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </>
  )
}