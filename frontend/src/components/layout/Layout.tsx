import { Outlet } from 'react-router-dom'

import { useAppStore } from '../../store/useAppStore'
import { Footer } from './Footer'
import { Navbar } from './Navbar'

export default function Layout() {
  const theme = useAppStore((state) => state.theme)

  document.documentElement.dataset.theme = theme

  return (
    <div className="app-shell">
      <Navbar />
      <main className="page-shell">
        <Outlet />
      </main>
      <Footer />
    </div>
  )
}
