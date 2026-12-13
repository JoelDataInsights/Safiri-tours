import { Link } from 'react-router-dom'
import PageHeader from '../components/PageHeader'

const groups = [
  ['Wild Kenya', 'Parks and reserves', ['Maasai Mara', 'Amboseli', 'Tsavo East and West', 'Lake Nakuru']],
  ['Coastal Escapes', 'Kenya\'s coast', ['Diani', 'Watamu', 'Malindi', 'Lamu']],
  ['Local Getaways', 'Short trips from Nairobi', ['Naivasha', 'Nanyuki', 'Nairobi National Park', 'Hell\'s Gate']],
]

export default function Destinations() {
  return (
    <>
      <PageHeader title="Destinations" />
      <div className="container py-5">
        <div className="row g-4">
          {groups.map(([title, sub, places]) => (
            <div className="col-lg-4" key={title}>
              <div className="card h-100 p-4 shadow-sm">
                <h4>{title}</h4>
                <p className="text-muted">{sub}</p>
                <ul className="mb-4">{places.map((p) => <li key={p}>{p}</li>)}</ul>
                <Link to="/packages" className="btn btn-primary rounded-pill mt-auto">View packages</Link>
              </div>
            </div>
          ))}
        </div>
      </div>
    </>
  )
}