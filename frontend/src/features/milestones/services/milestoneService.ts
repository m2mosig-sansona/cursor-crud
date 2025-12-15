import { apiClient } from '@/services/api/client';
import { Milestone, CreateMilestoneDto, UpdateMilestoneDto } from '../types/milestone.types';

export const milestoneService = {
  getAll: async (): Promise<Milestone[]> => {
    const response = await apiClient.get<Milestone[]>('/milestones');
    return response.data;
  },

  getById: async (id: string): Promise<Milestone> => {
    const response = await apiClient.get<Milestone>(`/milestones/${id}`);
    return response.data;
  },

  create: async (data: CreateMilestoneDto): Promise<{ id: string; status: string }> => {
    const response = await apiClient.post<{ id: string; status: string }>('/milestones', data);
    return response.data;
  },

  update: async (id: string, data: UpdateMilestoneDto): Promise<{ status: string }> => {
    const response = await apiClient.put<{ status: string }>(`/milestones/${id}`, data);
    return response.data;
  },

  delete: async (id: string): Promise<void> => {
    await apiClient.delete(`/milestones/${id}`);
  },
};
