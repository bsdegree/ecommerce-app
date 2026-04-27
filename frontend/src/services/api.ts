import axios from 'axios';

const api = axios.create({
  baseURL: '/api',
  headers: { 'Content-Type': 'application/json' },
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      localStorage.removeItem('user');
      if (!window.location.pathname.includes('/login')) {
        window.location.href = '/login';
      }
    }
    return Promise.reject(error);
  }
);

export default api;

export const authApi = {
  register: (data: { email: string; username: string; password: string; full_name?: string }) =>
    api.post('/auth/register', data),
  login: (data: { email: string; password: string }) =>
    api.post('/auth/login', data),
  getMe: () => api.get('/auth/me'),
  updateMe: (data: { full_name?: string; email?: string }) =>
    api.put('/auth/me', data),
};

export const productApi = {
  list: (params?: Record<string, string | number | boolean | undefined>) =>
    api.get('/products', { params }),
  get: (id: number) => api.get(`/products/${id}`),
  create: (data: Record<string, unknown>) => api.post('/products', data),
  update: (id: number, data: Record<string, unknown>) => api.put(`/products/${id}`, data),
  delete: (id: number) => api.delete(`/products/${id}`),
};

export const categoryApi = {
  list: () => api.get('/categories'),
  create: (data: { name: string; description?: string }) => api.post('/categories', data),
  delete: (id: number) => api.delete(`/categories/${id}`),
};

export const cartApi = {
  get: () => api.get('/cart'),
  add: (data: { product_id: number; quantity: number }) => api.post('/cart', data),
  update: (id: number, data: { quantity: number }) => api.put(`/cart/${id}`, data),
  remove: (id: number) => api.delete(`/cart/${id}`),
  clear: () => api.delete('/cart'),
};

export const orderApi = {
  create: (data: {
    shipping_address: string;
    shipping_city: string;
    shipping_zip: string;
    shipping_country: string;
    notes?: string;
  }) => api.post('/orders', data),
  list: (params?: Record<string, string | number>) => api.get('/orders', { params }),
  get: (id: number) => api.get(`/orders/${id}`),
  cancel: (id: number) => api.put(`/orders/${id}/cancel`),
};

export const adminApi = {
  dashboard: () => api.get('/admin/dashboard'),
  listUsers: (skip?: number, limit?: number) =>
    api.get('/admin/users', { params: { skip, limit } }),
  toggleUserActive: (id: number) => api.put(`/admin/users/${id}/toggle-active`),
  listOrders: (params?: Record<string, string | number>) =>
    api.get('/admin/orders', { params }),
  updateOrderStatus: (id: number, status: string) =>
    api.put(`/admin/orders/${id}/status`, { status }),
  listProducts: (params?: Record<string, string | number>) =>
    api.get('/admin/products', { params }),
};
