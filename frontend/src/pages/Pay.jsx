import { useEffect, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import api from '../api'
import PageHeader from '../components/PageHeader'

export default function Pay() {
  const { id } = useParams()
  const [booking, setBooking] = useState(null)
  const [phone, setPhone] = useState('')
  const [msg, setMsg] = useState('')
  const [state, setState] = useState('idle') // idle | waiting | success | failed

  useEffect(() => {
    api.get(`/bookings/${id}/`).then((res) => setBooking(res.data)).catch(() => setMsg('Booking not found'))
  }, [id])

  const poll = (paymentId, tries = 0) => {
    if (tries > 40) {
      setState('failed'); setMsg('Timed out. If you paid, your dashboard will update shortly.'); return
    }
    setTimeout(async () => {
      try {
        const { data } = await api.get(`/payments/${paymentId}/`)
        if (data.status === 'success') { setState('success'); setMsg('Payment received. Thank you!') }
        else if (data.status === 'pending') poll(paymentId, tries + 1)
        else { setState('failed'); setMsg(data.message || 'Payment was not completed.') }
      } catch { poll(paymentId, tries + 1) }
    }, 3000)
  }

  const submit = async (e) => {
    e.preventDefault()
    setMsg('')
    try {
      const { data } = await api.post(`/bookings/${id}/pay/mpesa/`, { phone })
      setState('waiting'); setMsg(data.message); poll(data.payment_id)
    } catch (err) {
      setState('idle')
      setMsg(err.response?.data?.error || 'Could not start payment')
    }
  }

  return (
    <>
      <PageHeader title="Complete Payment" />
      <div className="container py-5">
        <div className="row justify-content-center">
          <div className="col-lg-5">
            {booking && (
              <div className="card p-4 shadow-sm mb-4">
                <h5>Booking summary</h5>
                <p className="mb-1"><strong>Trip:</strong> {booking.package_title || booking.destination}</p>
                <p className="mb-1"><strong>Travel date:</strong> {booking.travel_date}</p>
                <p className="mb-1"><strong>Persons:</strong> {booking.persons}</p>
                <h4 className="text-primary mt-2 mb-0">Amount due: KES {booking.amount_due}</h4>
              </div>
            )}
            <form className="card p-4 shadow-sm" onSubmit={submit}>
              <h6>Pay with M-Pesa</h6>
              <input className="form-control mb-3" placeholder="07XXXXXXXX" value={phone}
                     onChange={(e) => setPhone(e.target.value)} disabled={state === 'waiting' || state === 'success'} />
              <button className="btn btn-success w-100 py-2" type="submit"
                      disabled={state === 'waiting' || state === 'success'}>
                {state === 'waiting' ? 'Waiting for PIN...' : 'Send M-Pesa prompt'}
              </button>
              {msg && <p className={`mt-3 mb-0 ${state === 'failed' ? 'text-danger' : 'text-success'}`}>{msg}</p>}
              <Link to="/dashboard" className="mt-3 text-center">Back to dashboard</Link>
            </form>
          </div>
        </div>
      </div>
    </>
  )
}