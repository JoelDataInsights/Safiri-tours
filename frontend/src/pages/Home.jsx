import { Link } from 'react-router-dom'

export default function Home() {
  return (
    <section className="text-center py-5 my-5">
      <h1>Escape the Ordinary</h1>
      <p>Guided safaris and customised tours across Kenya.</p>
      <Link className="btn btn-primary rounded-pill py-2 px-4" to="/packages">View packages</Link>
    </section>
  )
}