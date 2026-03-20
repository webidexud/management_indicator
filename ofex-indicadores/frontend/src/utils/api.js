import axios from 'axios'

const api = axios.create({ baseURL: '/api' })

export const getAreas = () => api.get('/areas').then(r => r.data)
export const getIndicadoresPorArea = (areaId) => api.get(`/areas/${areaId}/indicadores`).then(r => r.data)
export const getIndicador = (id) => api.get(`/indicadores/${id}`).then(r => r.data)

export const crearRegistro = (indicadorId, formData) =>
  api.post(`/indicadores/${indicadorId}/registros`, formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  }).then(r => r.data)

export const eliminarRegistro = (registroId) =>
  api.delete(`/registros/${registroId}`)

export default api
