import { Link, NavLink, useNavigate } from 'react-router-dom'
import { useAuth } from '../auth'

export default function Navbar() {
  const { user, logout } = useAuth()
  const navigate = useNavigate()
  const handleLogout = async () => { await logout(); navigate('/') }

  return (
    <>
      <div className="container-fluid bg-primary px-5 d-none d-lg-block">
        <div className="row gx-0">
          <div className="col-lg-8" />
          <div className="col-lg-4 text-center text-lg-end">
            <div className="d-inline-flex align-items-center" style={{ height: 45 }}>
              {user ? (
                <>
                  <Link to="/dashboard"><small className="me-3 text-light"><i className="fa fa-home me-2"></i>My Dashboard</small></Link>
                  <a href="#logout" onClick={(e) => { e.preventDefault(); handleLogout() }}>
                    <small className="me-3 text-light"><i className="fa fa-power-off me-2"></i>Log Out</small>
                  </a>
                </>
              ) : (
                <>
                  <Link to="/register"><small className="me-3 text-light"><i className="fa fa-user me-2"></i>Register</small></Link>
                  <Link to="/login"><small className="me-3 text-light"><i className="fa fa-sign-in-alt me-2"></i>Login</small></Link>
                </>
              )}
            </div>
          </div>
        </div>
      </div>

      <div className="container-fluid position-relative p-0">
        <nav className="navbar navbar-expand-lg navbar-light px-4 px-lg-5 py-3 py-lg-0">
          <Link to="/" className="navbar-brand p-0">
            <h1 className="m-0"><i className="fa fa-map-marker-alt me-3"></i>Safiri Tours</h1>
          </Link>
          <button className="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarCollapse">
            <span className="fa fa-bars"></span>
          </button>
          <div className="collapse navbar-collapse" id="navbarCollapse">
            <div className="navbar-nav ms-auto py-0">
              <NavLink to="/" end className="nav-item nav-link">Home</NavLink>
              <NavLink to="/about" className="nav-item nav-link">About</NavLink>
              <NavLink to="/services" className="nav-item nav-link">Services</NavLink>
              <NavLink to="/packages" className="nav-item nav-link">Packages</NavLink>
              <NavLink to="/blog" className="nav-item nav-link">Blog</NavLink>
              <div className="nav-item dropdown">
                <a href="#pages" className="nav-link dropdown-toggle" data-bs-toggle="dropdown" onClick={(e) => e.preventDefault()}>Pages</a>
                <div className="dropdown-menu m-0">
                  <Link to="/destinations" className="dropdown-item">Destinations</Link>
                  <Link to="/booking" className="dropdown-item">Travel Booking</Link>
                  <Link to="/gallery" className="dropdown-item">Our Gallery</Link>
                </div>
              </div>
              <NavLink to="/contact" className="nav-item nav-link">Contact</NavLink>
              {user && <NavLink to="/dashboard" className="nav-item nav-link d-lg-none">Dashboard</NavLink>}
              {!user && <NavLink to="/login" className="nav-item nav-link d-lg-none">Login</NavLink>}
            </div>
            <Link to="/booking" className="btn btn-primary rounded-pill py-2 px-4 ms-lg-4">Book Now</Link>
          </div>
        </nav>
      </div>
    </>
  )
}