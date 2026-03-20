import React, { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { getAreas, getIndicadoresPorArea } from '../utils/api'
import { ChevronRight, TrendingUp, Circle } from 'lucide-react'

export default function Home() {
  const [areas, setAreas] = useState([])
  const [conteos, setConteos] = useState({})
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    getAreas().then(async areasData => {
      setAreas(areasData)
      const c = {}
      await Promise.all(areasData.map(async a => {
        const inds = await getIndicadoresPorArea(a.id)
        c[a.id] = inds.length
      }))
      setConteos(c)
      setLoading(false)
    })
  }, [])

  const total = Object.values(conteos).reduce((s, v) => s + v, 0)

  if (loading) return <LoadingSkeleton />

  return (
    <div className="max-w-5xl mx-auto">
      {/* Header */}
      <div className="mb-8">
        <h1 className="text-2xl font-bold text-gray-900">Indicadores estratégicos</h1>
        <p className="text-gray-500 mt-1 text-sm">
          Oficina de Extensión — IDEXUD · {areas.length} áreas · {total} indicadores
        </p>
      </div>

      {/* Stats row */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-8">
        <StatCard label="Áreas" value={areas.length} color="#185FA5" />
        <StatCard label="Indicadores totales" value={total} color="#0F6E56" />
        <StatCard label="Financieros" value={conteos[1] || 0} color="#0F6E56" />
        <StatCard label="TI" value={conteos[2] || 0} color="#534AB7" />
      </div>

      {/* Areas grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {areas.map(area => (
          <Link
            key={area.id}
            to={`/area/${area.id}`}
            className="bg-white rounded-xl border border-gray-200 p-5 hover:shadow-md transition-all group"
          >
            <div className="flex items-start justify-between mb-3">
              <div className="flex items-center gap-2">
                <span
                  className="w-3 h-3 rounded-full flex-shrink-0"
                  style={{ backgroundColor: area.color_hex }}
                />
                <h2 className="font-semibold text-gray-800 text-sm leading-tight">{area.nombre}</h2>
              </div>
              <ChevronRight size={16} className="text-gray-300 group-hover:text-gray-500 transition-colors mt-0.5" />
            </div>
            <div className="flex items-center gap-2">
              <span
                className="text-2xl font-bold"
                style={{ color: area.color_hex }}
              >
                {conteos[area.id] || 0}
              </span>
              <span className="text-xs text-gray-400">indicadores</span>
            </div>
            <div className="mt-3 h-1 rounded-full bg-gray-100 overflow-hidden">
              <div
                className="h-full rounded-full transition-all"
                style={{
                  backgroundColor: area.color_hex,
                  width: `${Math.min(100, ((conteos[area.id] || 0) / 8) * 100)}%`
                }}
              />
            </div>
          </Link>
        ))}
      </div>
    </div>
  )
}

function StatCard({ label, value, color }) {
  return (
    <div className="bg-white rounded-xl border border-gray-200 p-4">
      <p className="text-xs text-gray-400 mb-1">{label}</p>
      <p className="text-2xl font-bold" style={{ color }}>{value}</p>
    </div>
  )
}

function LoadingSkeleton() {
  return (
    <div className="max-w-5xl mx-auto animate-pulse">
      <div className="h-7 bg-gray-200 rounded w-64 mb-2" />
      <div className="h-4 bg-gray-100 rounded w-48 mb-8" />
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-8">
        {[...Array(4)].map((_, i) => <div key={i} className="h-20 bg-gray-200 rounded-xl" />)}
      </div>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {[...Array(8)].map((_, i) => <div key={i} className="h-28 bg-gray-200 rounded-xl" />)}
      </div>
    </div>
  )
}
