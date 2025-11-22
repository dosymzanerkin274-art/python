import { Link, useLocation } from 'react-router-dom'
import './Layout.css'

function Layout({ children }) {
  const location = useLocation()

  return (
    <div className="layout">
      <nav className="navbar">
        <div className="nav-container">
          <Link to="/" className="nav-logo">
            Course<span className="logo-dot">.</span><span className="logo-ext">py</span>
          </Link>
          <div className="nav-menu">
            <Link 
              to="/lectures" 
              className={location.pathname.startsWith('/lectures') ? 'nav-link active' : 'nav-link'}
            >
              Лекции
            </Link>
            <Link 
              to="/tests" 
              className={location.pathname.startsWith('/tests') ? 'nav-link active' : 'nav-link'}
            >
              Тесты
            </Link>
            <Link 
              to="/videos" 
              className={location.pathname.startsWith('/videos') ? 'nav-link active' : 'nav-link'}
            >
              Видео
            </Link>
            <Link 
              to="/compiler" 
              className={location.pathname === '/compiler' ? 'nav-link active' : 'nav-link'}
            >
              Компилятор
            </Link>
          </div>
        </div>
      </nav>
      <main className="main-content">
        {children}
      </main>
    </div>
  )
}

export default Layout

