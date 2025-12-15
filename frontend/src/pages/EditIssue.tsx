import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { issueService } from '@/features/issues/services/issueService';
import { userService } from '@/features/users/services/userService';
import { milestoneService } from '@/features/milestones/services/milestoneService';
import { labelService } from '@/features/labels/services/labelService';
import { Issue } from '@/features/issues/types/issue.types';
import { User } from '@/features/users/types/user.types';
import { Milestone } from '@/features/milestones/types/milestone.types';
import { Label } from '@/features/labels/types/label.types';
import './Form.css';

export function EditIssue() {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);
  const [loadingData, setLoadingData] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [issue, setIssue] = useState<Issue | null>(null);
  const [users, setUsers] = useState<User[]>([]);
  const [milestones, setMilestones] = useState<Milestone[]>([]);
  const [labels, setLabels] = useState<Label[]>([]);
  const [selectedLabels, setSelectedLabels] = useState<Set<string>>(new Set());
  const [selectedAssignees, setSelectedAssignees] = useState<Set<string>>(new Set());
  
  const [formData, setFormData] = useState({
    title: '',
    description: '',
    milestone_id: '',
    status: 'open',
  });

  useEffect(() => {
    const fetchData = async () => {
      if (!id) return;
      try {
        const [issueData, usersData, milestonesData, labelsData] = await Promise.all([
          issueService.getById(id),
          userService.getAll(),
          milestoneService.getAll(),
          labelService.getAll(),
        ]);
        setIssue(issueData);
        setUsers(usersData);
        setMilestones(milestonesData);
        setLabels(labelsData);
        setSelectedLabels(new Set(issueData.label_ids));
        setSelectedAssignees(new Set(issueData.assignee_ids));
        setFormData({
          title: issueData.title,
          description: issueData.description || '',
          milestone_id: issueData.milestone_id || '',
          status: issueData.status,
        });
      } catch (err) {
        console.error('Failed to fetch data', err);
      } finally {
        setLoadingData(false);
      }
    };
    fetchData();
  }, [id]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!id) return;
    
    setLoading(true);
    setError(null);
    
    try {
      await issueService.update(id, {
        title: formData.title,
        description: formData.description || null,
        milestone_id: formData.milestone_id || null,
        status: formData.status,
      });
      
      // Update labels
      const currentLabelIds = new Set(issue?.label_ids || []);
      const labelsToAdd = Array.from(selectedLabels).filter(lid => !currentLabelIds.has(lid));
      const labelsToRemove = Array.from(currentLabelIds).filter(lid => !selectedLabels.has(lid));
      
      for (const labelId of labelsToAdd) {
        await issueService.addLabel(id, labelId);
      }
      for (const labelId of labelsToRemove) {
        await issueService.removeLabel(id, labelId);
      }
      
      // Update assignees
      const currentAssigneeIds = new Set(issue?.assignee_ids || []);
      const assigneesToAdd = Array.from(selectedAssignees).filter(aid => !currentAssigneeIds.has(aid));
      const assigneesToRemove = Array.from(currentAssigneeIds).filter(aid => !selectedAssignees.has(aid));
      
      for (const userId of assigneesToAdd) {
        await issueService.addAssignee(id, userId);
      }
      for (const userId of assigneesToRemove) {
        await issueService.removeAssignee(id, userId);
      }
      
      navigate(`/issues/${id}`);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to update issue');
    } finally {
      setLoading(false);
    }
  };

  const handleLabelToggle = (labelId: string) => {
    setSelectedLabels(prev => {
      const newSet = new Set(prev);
      if (newSet.has(labelId)) {
        newSet.delete(labelId);
      } else {
        newSet.add(labelId);
      }
      return newSet;
    });
  };

  const handleAssigneeToggle = (userId: string) => {
    setSelectedAssignees(prev => {
      const newSet = new Set(prev);
      if (newSet.has(userId)) {
        newSet.delete(userId);
      } else {
        newSet.add(userId);
      }
      return newSet;
    });
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement | HTMLSelectElement>) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  if (loadingData) return <div>Loading...</div>;
  if (!issue) return <div>Issue not found</div>;

  return (
    <div className="form-page">
      <h1>Edit Issue</h1>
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
          <label htmlFor="status">Status *</label>
          <select
            id="status"
            name="status"
            value={formData.status}
            onChange={handleChange}
            required
          >
            <option value="open">Open</option>
            <option value="in_progress">In Progress</option>
            <option value="closed">Closed</option>
          </select>
        </div>

        <div className="form-group">
          <label>Assignees</label>
          <div className="checkbox-group">
            {users.map((user) => (
              <label key={user.id} className="checkbox-label">
                <input
                  type="checkbox"
                  checked={selectedAssignees.has(user.id)}
                  onChange={() => handleAssigneeToggle(user.id)}
                />
                <span>{user.username} ({user.email})</span>
              </label>
            ))}
          </div>
        </div>

        <div className="form-group">
          <label>Labels</label>
          <div className="checkbox-group">
            {labels.map((label) => (
              <label key={label.id} className="checkbox-label">
                <input
                  type="checkbox"
                  checked={selectedLabels.has(label.id)}
                  onChange={() => handleLabelToggle(label.id)}
                />
                <span
                  className="label-badge"
                  style={{
                    backgroundColor: label.color,
                    color: '#fff',
                    padding: '0.25rem 0.5rem',
                    borderRadius: '4px',
                    marginLeft: '0.5rem',
                  }}
                >
                  {label.name}
                </span>
              </label>
            ))}
          </div>
        </div>

        <div className="form-actions">
          <button type="submit" className="btn btn-primary" disabled={loading}>
            {loading ? 'Updating...' : 'Update Issue'}
          </button>
          <button
            type="button"
            className="btn btn-secondary"
            onClick={() => navigate(`/issues/${id}`)}
          >
            Cancel
          </button>
        </div>
      </form>
    </div>
  );
}
