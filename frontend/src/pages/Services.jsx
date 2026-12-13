import PageHeader from '../components/PageHeader'

const services = [
  ['fa-binoculars', 'Wildlife Safaris', 'Trips to Kenya\'s parks and reserves, planned around your dates and budget.'],
  ['fa-car', 'Guided Game Drives', 'Game drives led by a guide who knows the area.'],
  ['fa-plane-arrival', 'Airport Transfers', 'Pick-up and drop-off arranged for your arrival and departure.'],
  ['fa-hotel', 'Accommodation Arrangements', 'Lodges, camps and hotels arranged to suit your trip.'],
  ['fa-sliders-h', 'Customised Tour Packages', 'Tell us what you want and we build the package around it.'],
  ['fa-calendar-alt', 'Multi-day Safari Experiences', 'Longer trips that combine several destinations.'],
]

export default function Services() {
  return (
    <>
      <PageHeader title="Our Services" />
      <div className="container py-5">
        <div className="row g-4">
          {services.map(([icon, title, text]) => (
            <div className="col-md-6 col-lg-4" key={title}>
              <div className="card h-100 border-primary p-4 text-center">
                <i className={`fa ${icon} fa-3x text-primary mb-3`}></i>
                <h5>{title}</h5>
                <p className="mb-0">{text}</p>
              </div>
            </div>
          ))}
        </div>
      </div>
    </>
  )
}