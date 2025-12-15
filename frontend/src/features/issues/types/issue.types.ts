export interface Issue {
  id: string;
  title: string;
  description: string | null;
  author_id: string;
  milestone_id: string | null;
  parent_issue_id: string | null;
  assignee_ids: string[];
  label_ids: string[];
  status: string;
  created_at: string;
  updated_at: string;
}

export interface CreateIssueDto {
  title: string;
  description?: string | null;
  author_id: string;
  milestone_id?: string | null;
  parent_issue_id?: string | null;
}

export interface UpdateIssueDto {
  title?: string;
  description?: string | null;
  milestone_id?: string | null;
  status?: string;
}
