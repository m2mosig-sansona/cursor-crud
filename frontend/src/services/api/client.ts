import axios from 'axios';

// In production (Docker), use relative URLs which will be proxied by nginx
// In development, use the configured API base URL
const isProduction = import.meta.env.PROD;
const API_BASE_URL = isProduction 
  ? '' // Empty string means relative URLs - nginx will proxy
  : (import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000');
const API_PREFIX = import.meta.env.VITE_API_PREFIX || '/api/v1';

export const apiClient = axios.create({
  baseURL: `${API_BASE_URL}${API_PREFIX}`,
  headers: {
    'Content-Type': 'application/json',
  },
});
