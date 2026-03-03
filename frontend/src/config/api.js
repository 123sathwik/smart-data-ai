export const API_BASE = import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

export const AI_QUERY_URL = `${API_BASE}/ai-query/`;
export const PREDICT_URL = `${API_BASE}/predict/`;
export const UPLOAD_URL = `${API_BASE}/upload/`;
export const AUTO_DASHBOARD_URL = `${API_BASE}/auto-dashboard`;
export const QUERY_DASHBOARD_URL = `${API_BASE}/query-dashboard`;
