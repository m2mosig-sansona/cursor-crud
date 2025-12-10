import axios from 'axios';
import { Milestone, Label, Author, Assignee, Issue } from './types';

const api = axios.create({
  baseURL: '/api',
  headers: {
    'Content-Type': 'application/json',
  },
});

// Milestone API
export const milestoneApi = {
  getAll: () => api.get<Milestone[]>('/milestones'),
  getById: (id: number) => api.get<Milestone>(`/milestones/${id}`),
  create: (data: Partial<Milestone>) => api.post<Milestone>('/milestones', data),
  update: (id: number, data: Partial<Milestone>) => api.put<Milestone>(`/milestones/${id}`, data),
  delete: (id: number) => api.delete(`/milestones/${id}`),
};

// Label API
export const labelApi = {
  getAll: () => api.get<Label[]>('/labels'),
  getById: (id: number) => api.get<Label>(`/labels/${id}`),
  create: (data: Partial<Label>) => api.post<Label>('/labels', data),
  update: (id: number, data: Partial<Label>) => api.put<Label>(`/labels/${id}`, data),
  delete: (id: number) => api.delete(`/labels/${id}`),
};

// Author API
export const authorApi = {
  getAll: () => api.get<Author[]>('/authors'),
  getById: (id: number) => api.get<Author>(`/authors/${id}`),
  create: (data: Partial<Author>) => api.post<Author>('/authors', data),
  update: (id: number, data: Partial<Author>) => api.put<Author>(`/authors/${id}`, data),
  delete: (id: number) => api.delete(`/authors/${id}`),
};

// Assignee API
export const assigneeApi = {
  getAll: () => api.get<Assignee[]>('/assignees'),
  getById: (id: number) => api.get<Assignee>(`/assignees/${id}`),
  create: (data: Partial<Assignee>) => api.post<Assignee>('/assignees', data),
  update: (id: number, data: Partial<Assignee>) => api.put<Assignee>(`/assignees/${id}`, data),
  delete: (id: number) => api.delete(`/assignees/${id}`),
};

// Issue API
export const issueApi = {
  getAll: () => api.get<Issue[]>('/issues'),
  getById: (id: number) => api.get<Issue>(`/issues/${id}`),
  create: (data: Partial<Issue>) => api.post<Issue>('/issues', data),
  update: (id: number, data: Partial<Issue>) => api.put<Issue>(`/issues/${id}`, data),
  delete: (id: number) => api.delete(`/issues/${id}`),
  getSubIssues: (id: number) => api.get<Issue[]>(`/issues/${id}/sub-issues`),
};

