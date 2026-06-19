import axios from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8000',
  timeout: 15000,
})

export const getDashboardStats = () => api.get('/api/dashboard/stats').then((r) => r.data)
export const getSentimentSummary = () => api.get('/api/sentiment/summary').then((r) => r.data)
export const getCorrelation = () => api.get('/api/sentiment/correlation').then((r) => r.data)
export const getArticles = (params) => api.get('/api/articles', { params }).then((r) => r.data)

export default api
