import { apiClient } from '@/services/api/client';
import { Issue, CreateIssueDto, UpdateIssueDto } from '../types/issue.types';

export const issueService = {
  getAll: async (): Promise<Issue[]> => {
    const response = await apiClient.get<Issue[]>('/issues');
    return response.data;
  },

  getById: async (id: string): Promise<Issue> => {
    const response = await apiClient.get<Issue>(`/issues/${id}`);
    return response.data;
  },

  create: async (data: CreateIssueDto): Promise<{ id: string; status: string }> => {
    const response = await apiClient.post<{ id: string; status: string }>('/issues', data);
    return response.data;
  },

  update: async (id: string, data: UpdateIssueDto): Promise<{ status: string }> => {
    const response = await apiClient.put<{ status: string }>(`/issues/${id}`, data);
    return response.data;
  },

  delete: async (id: string): Promise<void> => {
    await apiClient.delete(`/issues/${id}`);
  },

  addAssignee: async (issueId: string, userId: string): Promise<{ status: string }> => {
    const response = await apiClient.post<{ status: string }>(`/issues/${issueId}/assignees/${userId}`);
    return response.data;
  },

  removeAssignee: async (issueId: string, userId: string): Promise<{ status: string }> => {
    const response = await apiClient.delete<{ status: string }>(`/issues/${issueId}/assignees/${userId}`);
    return response.data;
  },

  addLabel: async (issueId: string, labelId: string): Promise<{ status: string }> => {
    const response = await apiClient.post<{ status: string }>(`/issues/${issueId}/labels/${labelId}`);
    return response.data;
  },

  removeLabel: async (issueId: string, labelId: string): Promise<{ status: string }> => {
    const response = await apiClient.delete<{ status: string }>(`/issues/${issueId}/labels/${labelId}`);
    return response.data;
  },
};
