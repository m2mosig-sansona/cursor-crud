import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { issueService } from '@/features/issues/services/issueService';
import { userService } from '@/features/users/services/userService';
import { milestoneService } from '@/features/milestones/services/milestoneService';
import { User } from '@/features/users/types/user.types';
import { Milestone } from '@/features/milestones/types/milestone.types';
import { Issue } from '@/features/issues/types/issue.types';
import './Form.css';

export function CreateIssue() {
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [users, setUsers] = useState<User[]>([]);
  const [milestones, setMilestones] = useState<Milestone[]>([]);
  const [issues, setIssues] = useState<Issue[]>([]);
  const [loadingData, setLoadingData] = useState(true);
  
  const [formData, setFormData] = useState({
    title: '',
    description: '',
    author_id: '',
    milestone_id: '',
    parent_issue_id: '',
  });

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [usersData, milestonesData, issuesData] = await Promise.all([
          userService.getAll(),
          milestoneService.getAll(),
          issueService.getAll(),
        ]);
        setUsers(usersData);
        setMilestones(milestonesData);
        setIssues(issuesData);
      } catch (err) {
        console.error('Failed to fetch data:', err);
      } finally {
        setLoadingData(false);
      }
    };
    fetchData();
  }, []);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    
    try {
      await issueService.create({
        title: formData.title,
        description: formData.description || null,
        author_id: formData.author_id,
        milestone_id: formData.milestone_id || null,
        parent_issue_id: formData.parent_issue_id || null,
      });
      navigate('/issues');
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to create issue');
    } finally {
      setLoading(false);
    }
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement | HTMLSelectElement>) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  if (loadingData) {
    return <div>Loading...</div>;
  }

  return (
    <div className="form-page">
      <h1>Create Issue</h1>
      <form onSubmit={handleSubmit} className="form">
        {error && <div className="error-message">{error}</div>}
        
        <div className="form-group">
          <label htmlFor="title">Title *</label>
          <input
            type="text"
            id="title"
            name="title"
            value={formData.title}
            onChange={handleChange}
            required
          />
        </div>

        <div className="form-group">
          <label htmlFor="description">Description</label>
          <textarea
            id="description"
            name="description"
            value={formData.description}
            onChange={handleChange}
            rows={6}
          />
        </div>

        <div className="form-group">
          <label htmlFor="author_id">Author *</label>
          <select
            id="author_id"
            name="author_id"
            value={formData.author_id}
            onChange={handleChange}
            required
          >
            <option value="">Select an author</option>
            {users.map((user) => (
              <option key={user.id} value={user.id}>
                {user.username} ({user.email})
              </option>
            ))}
          </select>
        </div>

        <div className="form-group">
          <label htmlFor="milestone_id">Milestone</label>
          <select
            id="milestone_id"
            name="milestone_id"
            value={formData.milestone_id}
            onChange={handleChange}
          >
            <option value="">None</option>
            {milestones.map((milestone) => (
              <option key={milestone.id} value={milestone.id}>
                {milestone.title}
              </option>
            ))}
          </select>
        </div>

        <div className="form-group">
          <label htmlFor="parent_issue_id">Parent Issue (for sub-issues)</label>
          <select
            id="parent_issue_id"
            name="parent_issue_id"
            value={formData.parent_issue_id}
            onChange={handleChange}
          >
            <option value="">None</option>
            {issues.map((issue) => (
              <option key={issue.id} value={issue.id}>
                {issue.title}
              </option>
            ))}
          </select>
          <small>Leave empty if this is not a sub-issue</small>
        </div>

        <div className="form-actions">
          <button type="submit" className="btn btn-primary" disabled={loading}>
            {loading ? 'Creating...' : 'Create Issue'}
          </button>
          <button
            type="button"
            className="btn btn-secondary"
            onClick={() => navigate('/issues')}
          >
            Cancel
          </button>
        </div>
      </form>
    </div>
  );
}
