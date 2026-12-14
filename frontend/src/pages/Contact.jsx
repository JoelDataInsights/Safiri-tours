import { useState } from 'react'
import api from '../api'
import PageHeader from '../components/PageHeader'

const empty = { name: '', email: '', subject: '', message: '' }

export default function Contact() {
  const [form, setForm] = useState(empty)
  const [errors, setErrors] = useState({})
  const [sent, setSent] = useState(false)

  const submit = async (e) => {
    e.preventDefault()
    setErrors({})
    setSent(false)
    try {
      await api.post('/contact/', form)
      setSent(true)
      setForm(empty)
    } catch (err) {
      setErrors(err.response?.data || {})
    }
  }

  const err = (name) => errors[name] && <p className="text-danger small mb-0">{String(errors[name])}</p>
  const set = (name) => (e) => setForm({ ...form, [name]: e.target.value })

  return (
    <>
      <PageHeader title="Contact Us" />
      <div className="container py-5">

        <div className="row g-5 justify-content-center">
          <div className="col-lg-4">
            <h4 className="mb-3">Get in touch</h4>
            <p className="mb-1"><i className="fas fa-home me-2"></i>Krishna Centre, Nairobi, Kenya</p>
            <p className="mb-1"><i className="fas fa-envelope me-2"></i>onyangojoel11@outlook.com</p>
            <p className="mb-0"><i className="fas fa-phone me-2"></i>+254 792 311 875</p>
          </div>
          <div className="col-lg-6">
            <form className="card p-4 shadow-sm" onSubmit={submit}>
              {sent && <p className="text-success">Message sent. We will reply shortly.</p>}
              <div className="mb-3"><input className="form-control" placeholder="Your name" value={form.name} onChange={set('name')} />{err('name')}</div>
              <div className="mb-3"><input className="form-control" type="email" placeholder="Your email" value={form.email} onChange={set('email')} />{err('email')}</div>
              <div className="mb-3"><input className="form-control" placeholder="Subject" value={form.subject} onChange={set('subject')} />{err('subject')}</div>
              <div className="mb-3"><textarea className="form-control" rows="5" placeholder="Message" value={form.message} onChange={set('message')} />{err('message')}</div>
              <button className="btn btn-primary w-100 py-3" type="submit">Send message</button>
            </form>
          </div>
        </div>
      </div>
            <div className="container-fluid px-0">
        <iframe
          title="Safiri Tours location"
          src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3988.847310854677!2d36.80130487569064!3d-1.264100535603781!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x182f171535b9cc43%3A0x57999edb4479ee45!2sKrishna%20Centre%2C%20708%20Woodvale%20Grv%2C%20Nairobi!5e0!3m2!1sen!2ske!4v1797216587326!5m2!1sen!2ske"
          width="100%"
          height="450"
          style={{ border: 0, display: 'block' }}
          allowFullScreen
          loading="lazy"
          referrerPolicy="strict-origin-when-cross-origin"
        />
      </div>     
    </>
  )
}