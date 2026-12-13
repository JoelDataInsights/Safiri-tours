import { useEffect, useState } from 'react'
import api from '../api'
import PackageCard from '../components/PackageCard'
import PageHeader from '../components/PageHeader'

const CATEGORIES = [
  { key: 'all', label: 'Seasonal Trips' },
  { key: 'safari', label: 'Wild Kenya' },
  { key: 'beach', label: 'Coastal Escapes' },
  { key: 'staycation', label: 'Local Getaways' },
]

export default function Packages() {
  const [packages, setPackages] = useState([])
  const [selected, setSelected] = useState('all')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    api.get('/packages/')
      .then((res) => setPackages(res.data.results ?? res.data))
      .catch(() => setError('Could not load packages'))
      .finally(() => setLoading(false))
  }, [])

  if (loading) return <p>Loading...</p>
  if (error) return <p>{error}</p>

  const visible = selected === 'all'
    ? packages
    : packages.filter((p) => p.category === selected)

  return (
    <>
      <PageHeader title="Travel Packages" />
      <div className="container-fluid packages py-5">
        <div className="container py-5">
          <div className="text-center mb-5">
            {CATEGORIES.map((c) => (
              <button
                key={c.key}
                type="button"
                onClick={() => setSelected(c.key)}
                className={`btn btn-sm rounded-pill mx-1 ${selected === c.key ? 'btn-primary' : 'btn-outline-primary'}`}
              >
                {c.label}
              </button>
            ))}
          </div>
          <div className="row g-4">
            {visible.map((p) => <PackageCard key={p.id} pkg={p} />)}
            {visible.length === 0 && <p className="text-center">No packages in this category yet.</p>}
          </div>
        </div>
      </div>
    </>
  )
}