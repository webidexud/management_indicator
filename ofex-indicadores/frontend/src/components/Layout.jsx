import React, { useEffect, useState } from 'react'
import { Link, useLocation, useNavigate } from 'react-router-dom'
import { getAreas } from '../utils/api'
import { LayoutDashboard, ChevronRight, Building2, Menu, X } from 'lucide-react'

export default function Layout({ children }) {
  const [areas, setAreas] = useState([])
  const [sidebarOpen, setSidebarOpen] = useState(true)
  const location = useLocation()
  const navigate = useNavigate()

  useEffect(() => {
    getAreas().then(setAreas).catch(console.error)
  }, [])

  const currentAreaId = location.pathname.startsWith('/area/')
    ? parseInt(location.pathname.split('/')[2])
    : location.pathname.startsWith('/indicador/')
      ? null : null

  return (
    <div className="flex h-screen overflow-hidden bg-gray-50">
      {/* Sidebar */}
      <aside
        className={`${sidebarOpen ? 'w-72' : 'w-0 overflow-hidden'} transition-all duration-300 flex-shrink-0 bg-white border-r border-gray-200 flex flex-col`}
      >
        {/* Logo */}
        <div className="px-5 py-4 border-b border-gray-100">
          <div className="flex items-center gap-2">
            <div className="w-8 h-8 rounded-lg flex items-center justify-center" style={{ background: '#185FA5' }}>
              <LayoutDashboard size={16} className="text-white" />
            </div>
            <div>
              <p className="text-xs font-bold text-gray-800 leading-tight">OFEX — IDEXUD</p>
              <p className="text-xs text-gray-400 leading-tight">Gestión de indicadores</p>
            </div>
          </div>
        </div>

        {/* Nav */}
        <nav className="flex-1 overflow-y-auto py-3 px-3">
          <Link
            to="/"
            className={`flex items-center gap-2 px-3 py-2 rounded-lg text-sm mb-1 transition-colors ${
              location.pathname === '/'
                ? 'bg-blue-50 text-blue-700 font-medium'
                : 'text-gray-600 hover:bg-gray-50'
            }`}
          >
            <LayoutDashboard size={15} />
            Resumen general
          </Link>

          <p className="text-xs font-semibold text-gray-400 uppercase tracking-wider px-3 mt-4 mb-2">Áreas</p>

          {areas.map(area => (
            <Link
              key={area.id}
              to={`/area/${area.id}`}
              className={`flex items-center gap-2 px-3 py-2 rounded-lg text-sm mb-0.5 transition-colors ${
                location.pathname === `/area/${area.id}`
                  ? 'bg-opacity-10 font-medium'
                  : 'text-gray-600 hover:bg-gray-50'
              }`}
              style={
                location.pathname === `/area/${area.id}`
                  ? { backgroundColor: area.color_hex + '18', color: area.color_hex }
                  : {}
              }
            >
              <span
                className="w-2.5 h-2.5 rounded-full flex-shrink-0"
                style={{ backgroundColor: area.color_hex }}
              />
              <span className="truncate">{area.nombre}</span>
              <ChevronRight size={13} className="ml-auto flex-shrink-0 opacity-40" />
            </Link>
          ))}
        </nav>

        <div className="px-5 py-3 border-t border-gray-100">
          <p className="text-xs text-gray-400">Oficina de Extensión · IDEXUD</p>
        </div>
      </aside>

      {/* Main */}
      <div className="flex-1 flex flex-col overflow-hidden">
        {/* Topbar */}
        <header className="bg-white border-b border-gray-200 px-5 py-3 flex items-center gap-3 flex-shrink-0">
          <button
            onClick={() => setSidebarOpen(v => !v)}
            className="p-1.5 rounded-lg hover:bg-gray-100 text-gray-500 transition-colors"
          >
            {sidebarOpen ? <X size={18} /> : <Menu size={18} />}
          </button>
          <Breadcrumb areas={areas} />
        </header>

        {/* Content */}
        <main className="flex-1 overflow-y-auto p-6">
          {children}
        </main>
      </div>
    </div>
  )
}

function Breadcrumb({ areas }) {
  const location = useLocation()
  const parts = []

  if (location.pathname === '/') {
    parts.push({ label: 'Resumen general' })
  } else if (location.pathname.startsWith('/area/')) {
    const id = parseInt(location.pathname.split('/')[2])
    const area = areas.find(a => a.id === id)
    parts.push({ label: 'Áreas', href: '/' })
    if (area) parts.push({ label: area.nombre, color: area.color_hex })
  } else if (location.pathname.startsWith('/indicador/')) {
    parts.push({ label: 'Indicadores' })
  }

  return (
    <nav className="flex items-center gap-1 text-sm text-gray-500">
      {parts.map((p, i) => (
        <React.Fragment key={i}>
          {i > 0 && <ChevronRight size={13} className="text-gray-300" />}
          {p.href
            ? <Link to={p.href} className="hover:text-blue-600 transition-colors">{p.label}</Link>
            : <span className="font-medium" style={p.color ? { color: p.color } : { color: '#1a1a1a' }}>{p.label}</span>
          }
        </React.Fragment>
      ))}
    </nav>
  )
}
