import { useParams, Link } from 'react-router-dom';
import { issueService } from '@/features/issues/services/issueService';
import { userService } from '@/features/users/services/userService';
import { labelService } from '@/features/labels/services/labelService';
import { milestoneService } from '@/features/milestones/services/milestoneService';
import { Issue } from '@/features/issues/types/issue.types';
import { User } from '@/features/users/types/user.types';
import { Label } from '@/features/labels/types/label.types';
import { Milestone } from '@/features/milestones/types/milestone.types';
import { useEffect, useState } from 'react';
import './Detail.css';

export function IssueDetail() {
  const { id } = useParams<{ id: string }>();
  const [issue, setIssue] = useState<Issue | null>(null);
  const [users, setUsers] = useState<User[]>([]);
  const [labels, setLabels] = useState<Label[]>([]);
  const [milestones, setMilestones] = useState<Milestone[]>([]);
  const [loading, setLoading] = useState(true);
  const [loadingLabels, setLoadingLabels] = useState(false);

  useEffect(() => {
    const fetchData = async () => {
      if (!id) return;
      try {
        const [issueData, usersData, labelsData, milestonesData] = await Promise.all([
          issueService.getById(id),
          userService.getAll(),
          labelService.getAll(),
          milestoneService.getAll(),
        ]);
        setIssue(issueData);
        setUsers(usersData);
        setLabels(labelsData);
        setMilestones(milestonesData);
      } catch (err) {
        console.error('Failed to fetch data', err);
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, [id]);

  const handleAddLabel = async (labelId: string) => {
    if (!id) return;
    setLoadingLabels(true);
    try {
      await issueService.addLabel(id, labelId);
      const updatedIssue = await issueService.getById(id);
      setIssue(updatedIssue);
    } catch (err) {
      console.error('Failed to add label', err);
    } finally {
      setLoadingLabels(false);
    }
  };

  const handleRemoveLabel = async (labelId: string) => {
    if (!id) return;
    setLoadingLabels(true);
    try {
      await issueService.removeLabel(id, labelId);
      const updatedIssue = await issueService.getById(id);
      setIssue(updatedIssue);
    } catch (err) {
      console.error('Failed to remove label', err);
    } finally {
      setLoadingLabels(false);
    }
  };

  const handleAddAssignee = async (userId: string) => {
    if (!id) return;
    setLoadingLabels(true);
    try {
      await issueService.addAssignee(id, userId);
      const updatedIssue = await issueService.getById(id);
      setIssue(updatedIssue);
    } catch (err) {
      console.error('Failed to add assignee', err);
    } finally {
      setLoadingLabels(false);
    }
  };

  const handleRemoveAssignee = async (userId: string) => {
    if (!id) return;
    setLoadingLabels(true);
    try {
      await issueService.removeAssignee(id, userId);
      const updatedIssue = await issueService.getById(id);
      setIssue(updatedIssue);
    } catch (err) {
      console.error('Failed to remove assignee', err);
    } finally {
      setLoadingLabels(false);
    }
  };

  if (loading) return <div>Loading...</div>;
  if (!issue) return <div>Issue not found</div>;

  const issueLabels = labels.filter(l => issue.label_ids.includes(l.id));
  const issueAssignees = users.filter(u => issue.assignee_ids.includes(u.id));
  const author = users.find(u => u.id === issue.author_id);
  const milestone = milestones.find(m => m.id === issue.milestone_id);
  const availableLabels = labels.filter(l => !issue.label_ids.includes(l.id));
  const availableAssignees = users.filter(u => !issue.assignee_ids.includes(u.id));

  return (
    <div className="detail-page">
      <Link to="/issues" className="back-link">← Back to Issues</Link>
      <div className="detail-card">
        <div className="detail-header">
          <h1>{issue.title}</h1>
          <Link to={`/issues/${id}/edit`} className="btn btn-primary">Edit</Link>
        </div>
        <div className="detail-info">
          {issue.description && <p><strong>Description:</strong> {issue.description}</p>}
          <p><strong>Status:</strong> <span className={`status ${issue.status}`}>{issue.status}</span></p>
          
          <div className="detail-section">
            <strong>Author:</strong>
            {author ? (
              <Link to={`/users/${author.id}`} className="link">{author.username}</Link>
            ) : (
              <span>Unknown (ID: {issue.author_id})</span>
            )}
          </div>

          {milestone && (
            <div className="detail-section">
              <strong>Milestone:</strong>
              <Link to={`/milestones/${milestone.id}`} className="link">{milestone.title}</Link>
            </div>
          )}

          {issue.parent_issue_id && (
            <div className="detail-section">
              <strong>Parent Issue:</strong>
              <Link to={`/issues/${issue.parent_issue_id}`} className="link">View Parent Issue</Link>
            </div>
          )}

          <div className="detail-section">
            <strong>Assignees ({issueAssignees.length}):</strong>
            <div className="tag-list">
              {issueAssignees.map((user) => (
                <span key={user.id} className="tag">
                  <Link to={`/users/${user.id}`} className="link">{user.username}</Link>
                  <button
                    onClick={() => handleRemoveAssignee(user.id)}
                    disabled={loadingLabels}
                    className="tag-remove"
                    title="Remove assignee"
                  >
                    ×
                  </button>
                </span>
              ))}
              {availableAssignees.length > 0 && (
                <select
                  onChange={(e) => {
                    if (e.target.value) {
                      handleAddAssignee(e.target.value);
                      e.target.value = '';
                    }
                  }}
                  disabled={loadingLabels}
                  className="tag-select"
                >
                  <option value="">+ Add assignee</option>
                  {availableAssignees.map((user) => (
                    <option key={user.id} value={user.id}>
                      {user.username}
                    </option>
                  ))}
                </select>
              )}
            </div>
          </div>

          <div className="detail-section">
            <strong>Labels ({issueLabels.length}):</strong>
            <div className="tag-list">
              {issueLabels.map((label) => (
                <span
                  key={label.id}
                  className="tag label-tag"
                  style={{ backgroundColor: label.color, color: '#fff' }}
                >
                  {label.name}
                  <button
                    onClick={() => handleRemoveLabel(label.id)}
                    disabled={loadingLabels}
                    className="tag-remove"
                    title="Remove label"
                  >
                    ×
                  </button>
                </span>
              ))}
              {availableLabels.length > 0 && (
                <select
                  onChange={(e) => {
                    if (e.target.value) {
                      handleAddLabel(e.target.value);
                      e.target.value = '';
                    }
                  }}
                  disabled={loadingLabels}
                  className="tag-select"
                >
                  <option value="">+ Add label</option>
                  {availableLabels.map((label) => (
                    <option key={label.id} value={label.id}>
                      {label.name}
                    </option>
                  ))}
                </select>
              )}
            </div>
          </div>

          <p><strong>Created:</strong> {new Date(issue.created_at).toLocaleString()}</p>
          <p><strong>Updated:</strong> {new Date(issue.updated_at).toLocaleString()}</p>
        </div>
      </div>
    </div>
  );
}
