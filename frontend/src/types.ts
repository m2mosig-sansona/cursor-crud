export interface Milestone {
  id: number;
  title: string;
  description?: string;
  due_date?: string;
  created_at: string;
  updated_at: string;
}

export interface Label {
  id: number;
  name: string;
  color: string;
  description?: string;
  created_at: string;
}

export interface Author {
  id: number;
  name: string;
  email: string;
  created_at: string;
}

export interface Assignee {
  id: number;
  name: string;
  email: string;
  created_at: string;
}

export interface Issue {
  id: number;
  title: string;
  description?: string;
  status: string;
  priority: string;
  created_at: string;
  updated_at: string;
  author_id: number;
  milestone_id?: number;
  parent_issue_id?: number;
  labels: Label[];
  assignees: Assignee[];
  author: Author;
  milestone?: Milestone;
  sub_issues?: Issue[];
}

