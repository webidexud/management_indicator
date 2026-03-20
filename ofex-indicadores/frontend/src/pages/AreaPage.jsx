import React, { useEffect, useState } from 'react'
import { useParams, Link } from 'react-router-dom'
import { getAreas, getIndicadoresPorArea } from '../utils/api'
import { ChevronRight, BarChart2, Hash, AlignLeft } from 'lucide-react'

const TIPO_ICON = {
  porcentaje: { icon: BarChart2, label: '%', bg: 'bg-blue-50', text: 'text-blue-600' },
  numero:     { icon: Hash,      label: 'N°', bg: 'bg-purple-50', text: 'text-purple-600' },
  texto:      { icon: AlignLeft, label: 'Texto', bg: 'bg-amber-50', text: 'text-amber-600' },
}

export default function AreaPage() {
  const { areaId } = useParams()
  const [area, setArea] = useState(null)
  const [indicadores, setIndicadores] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    Promise.all([
      getAreas(),
      getIndicadoresPorArea(areaId)
    ]).then(([areas, inds]) => {
      setArea(areas.find(a => a.id === parseInt(areaId)))
      setIndicadores(inds)
      setLoading(false)
    })
  }, [areaId])

  if (loading) return <div className="animate-pulse space-y-3">{[...Array(5)].map((_, i) => <div key={i} className="h-24 bg-gray-200 rounded-xl" />)}</div>
  if (!area) return <p className="text-gray-500">Área no encontrada.</p>

  return (
    <div className="max-w-4xl mx-auto">
      {/* Area header */}
      <div className="mb-6 flex items-center gap-3">
        <div className="w-10 h-10 rounded-xl flex items-center justify-center" style={{ backgroundColor: area.color_hex + '20' }}>
          <span className="w-4 h-4 rounded-full" style={{ backgroundColor: area.color_hex }} />
        </div>
        <div>
          <h1 className="text-xl font-bold text-gray-900">{area.nombre}</h1>
          <p className="text-sm text-gray-400">{indicadores.length} indicadores</p>
        </div>
      </div>

      {/* Indicator list */}
      <div className="space-y-3">
        {indicadores.map((ind, idx) => {
          const tipo = TIPO_ICON[ind.tipo_medicion] || TIPO_ICON.texto
          return (
            <Link
              key={ind.id}
              to={`/indicador/${ind.id}`}
              className="bg-white rounded-xl border border-gray-200 p-5 flex items-start gap-4 hover:shadow-md transition-all group"
            >
              {/* Number */}
              <span
                className="w-8 h-8 rounded-lg flex items-center justify-center text-sm font-bold flex-shrink-0 mt-0.5"
                style={{ backgroundColor: area.color_hex + '18', color: area.color_hex }}
              >
                {idx + 1}
              </span>

              {/* Content */}
              <div className="flex-1 min-w-0">
                <h3 className="font-semibold text-gray-800 text-sm leading-snug mb-1">{ind.nombre}</h3>
                <p className="text-xs text-gray-400 line-clamp-2">{ind.descripcion}</p>
                <div className="flex items-center gap-2 mt-2">
                  <span className={`inline-flex items-center gap-1 text-xs px-2 py-0.5 rounded-full font-medium ${tipo.bg} ${tipo.text}`}>
                    <tipo.icon size={11} />
                    {tipo.label}
                  </span>
                  <span className="text-xs text-gray-400">{ind.frecuencia}</span>
                </div>
              </div>

              <ChevronRight size={16} className="text-gray-300 group-hover:text-gray-500 transition-colors flex-shrink-0 mt-1" />
            </Link>
          )
        })}
      </div>
    </div>
  )
}
