import { apiClient } from '@/services/api/client';
import { Label, CreateLabelDto, UpdateLabelDto } from '../types/label.types';

export const labelService = {
  getAll: async (): Promise<Label[]> => {
    const response = await apiClient.get<Label[]>('/labels');
    return response.data;
  },

  getById: async (id: string): Promise<Label> => {
    const response = await apiClient.get<Label>(`/labels/${id}`);
    return response.data;
  },

  create: async (data: CreateLabelDto): Promise<{ id: string; status: string }> => {
    const response = await apiClient.post<{ id: string; status: string }>('/labels', data);
    return response.data;
  },

  update: async (id: string, data: UpdateLabelDto): Promise<{ status: string }> => {
    const response = await apiClient.put<{ status: string }>(`/labels/${id}`, data);
    return response.data;
  },

  delete: async (id: string): Promise<void> => {
    await apiClient.delete(`/labels/${id}`);
  },
};
