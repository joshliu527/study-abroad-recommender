// API base URL — auto-detects environment
// In dev (Vite), uses the /api proxy; in production, uses the deployed backend
const API_BASE = import.meta.env.VITE_API_URL || '/api'

export default API_BASE
