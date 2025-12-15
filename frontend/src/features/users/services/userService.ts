import { apiClient } from '@/services/api/client';
import { User, CreateUserDto, UpdateUserDto } from '../types/user.types';

export const userService = {
  getAll: async (): Promise<User[]> => {
    const response = await apiClient.get<User[]>('/users');
    return response.data;
  },

  getById: async (id: string): Promise<User> => {
    const response = await apiClient.get<User>(`/users/${id}`);
    return response.data;
  },

  create: async (data: CreateUserDto): Promise<{ id: string; status: string }> => {
    const response = await apiClient.post<{ id: string; status: string }>('/users', data);
    return response.data;
  },

  update: async (id: string, data: UpdateUserDto): Promise<{ status: string }> => {
    const response = await apiClient.put<{ status: string }>(`/users/${id}`, data);
    return response.data;
  },

  delete: async (id: string): Promise<void> => {
    await apiClient.delete(`/users/${id}`);
  },
};
