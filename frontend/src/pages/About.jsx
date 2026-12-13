import { Link } from 'react-router-dom'
import PageHeader from '../components/PageHeader'

export default function About() {
  return (
    <>
      <PageHeader title="About Us" />
      <div className="container py-5">
        <div className="row justify-content-center">
          <div className="col-lg-8">
            <h2 className="mb-4">Escape the Ordinary</h2>
            <p>Safiri Tours is a new Kenyan travel business built on a simple idea: a safari should be easy to plan and honest about what it includes.</p>
            <p>We arrange wildlife safaris, guided game drives and airport transfers, and tailor each trip to your dates, budget and group size. We confirm the details with you before any payment is requested.</p>
            <Link to="/booking" className="btn btn-primary rounded-pill py-2 px-4 mt-2">Plan your trip</Link>
          </div>
        </div>
      </div>
    </>
  )
}