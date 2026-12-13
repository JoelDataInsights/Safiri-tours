import { Link } from 'react-router-dom'

export default function PackageCard({ pkg }) {
  return (
    <div className="col-lg-4 col-md-6">
      <div className="packages-item">
        <div className="packages-img">
          <img src={pkg.image || '/img/packages-1.jpg'} className="img-fluid w-100 rounded-top" alt={pkg.title} />
          <div className="packages-info d-flex border border-start-0 border-end-0 position-absolute"
               style={{ width: '100%', bottom: 0, left: 0, zIndex: 5 }}>
            <small className="flex-fill text-center border-end py-2"><i className="fa fa-map-marker-alt me-2"></i>{pkg.location}</small>
            <small className="flex-fill text-center border-end py-2"><i className="fa fa-calendar-alt me-2"></i>{pkg.days} day{pkg.days === 1 ? '' : 's'}</small>
            <small className="flex-fill text-center py-2"><i className="fa fa-user me-2"></i>Up to {pkg.max_persons}</small>
          </div>
          <div className="packages-price py-2 px-4">KES {pkg.price}</div>
        </div>
        <div className="packages-content bg-light">
          <div className="p-4 pb-0">
            <h5 className="mb-2">{pkg.title}</h5>
            <p className="mb-4">{pkg.description}</p>
          </div>
          <div className="row bg-primary rounded-bottom mx-0">
            <div className="col-12 text-center px-0">
              <Link to={`/booking?package=${pkg.id}`} className="btn-hover btn text-white py-2 px-4">Book Now</Link>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}