import { Link } from 'react-router-dom';
import { issueService } from '@/features/issues/services/issueService';
import { Issue } from '@/features/issues/types/issue.types';
import { useEffect, useState } from 'react';
import './List.css';

export function Issues() {
  const [issues, setIssues] = useState<Issue[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchIssues = async () => {
      try {
        const data = await issueService.getAll();
        setIssues(data);
      } catch (err) {
        console.error('Failed to fetch issues', err);
      } finally {
        setLoading(false);
      }
    };
    fetchIssues();
  }, []);

  if (loading) return <div>Loading...</div>;

  return (
    <div className="list-page">
      <div className="page-header">
        <h1>Issues</h1>
        <Link to="/issues/new" className="btn btn-primary">Create Issue</Link>
      </div>
      <div className="list">
        {issues.map((issue) => (
          <div key={issue.id} className="card">
            <div className="card-info">
              <h3>{issue.title}</h3>
              {issue.description && <p>{issue.description}</p>}
              <div className="meta">
                <span className={`status ${issue.status}`}>{issue.status}</span>
                {issue.parent_issue_id && <span className="sub-issue">Sub-issue</span>}
                {issue.assignee_ids.length > 0 && <span>Assignees: {issue.assignee_ids.length}</span>}
                {issue.label_ids.length > 0 && <span>Labels: {issue.label_ids.length}</span>}
              </div>
            </div>
            <Link to={`/issues/${issue.id}`} className="btn btn-secondary">View</Link>
          </div>
        ))}
      </div>
    </div>
  );
}
