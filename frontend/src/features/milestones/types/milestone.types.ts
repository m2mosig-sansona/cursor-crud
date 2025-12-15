export interface Milestone {
  id: string;
  title: string;
  description: string | null;
  due_date: string | null;
  is_completed: boolean;
}

export interface CreateMilestoneDto {
  title: string;
  description?: string | null;
  due_date?: string | null;
}

export interface UpdateMilestoneDto {
  title?: string;
  description?: string | null;
  due_date?: string | null;
  is_completed?: boolean;
}
