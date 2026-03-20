import React from 'react'
import { Routes, Route } from 'react-router-dom'
import Layout from './components/Layout'
import Home from './pages/Home'
import AreaPage from './pages/AreaPage'
import IndicadorPage from './pages/IndicadorPage'

export default function App() {
  return (
    <Layout>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/area/:areaId" element={<AreaPage />} />
        <Route path="/indicador/:indicadorId" element={<IndicadorPage />} />
      </Routes>
    </Layout>
  )
}
