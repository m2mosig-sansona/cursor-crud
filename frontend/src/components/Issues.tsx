import React, { useState, useEffect } from 'react';
import { issueApi, milestoneApi, labelApi, authorApi, assigneeApi } from '../api';
import { Issue, Milestone, Label, Author, Assignee } from '../types';

const Issues: React.FC = () => {
  const [issues, setIssues] = useState<Issue[]>([]);
  const [milestones, setMilestones] = useState<Milestone[]>([]);
  const [labels, setLabels] = useState<Label[]>([]);
  const [authors, setAuthors] = useState<Author[]>([]);
  const [assignees, setAssignees] = useState<Assignee[]>([]);
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [editingIssue, setEditingIssue] = useState<Issue | null>(null);
  const [formData, setFormData] = useState({
    title: '',
    description: '',
    status: 'open',
    priority: 'medium',
    author_id: 0,
    milestone_id: 0,
    parent_issue_id: 0,
    label_ids: [] as number[],
    assignee_ids: [] as number[],
  });

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      const [issuesRes, milestonesRes, labelsRes, authorsRes, assigneesRes] = await Promise.all([
        issueApi.getAll(),
        milestoneApi.getAll(),
        labelApi.getAll(),
        authorApi.getAll(),
        assigneeApi.getAll(),
      ]);
      setIssues(issuesRes.data);
      setMilestones(milestonesRes.data);
      setLabels(labelsRes.data);
      setAuthors(authorsRes.data);
      setAssignees(assigneesRes.data);
    } catch (error) {
      console.error('Error loading data:', error);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      const submitData = {
        ...formData,
        milestone_id: formData.milestone_id || undefined,
        parent_issue_id: formData.parent_issue_id || undefined,
      };
      if (editingIssue) {
        await issueApi.update(editingIssue.id, submitData);
      } else {
        await issueApi.create(submitData);
      }
      setIsModalOpen(false);
      setEditingIssue(null);
      resetForm();
      loadData();
    } catch (error) {
      console.error('Error saving issue:', error);
    }
  };

  const handleEdit = (issue: Issue) => {
    setEditingIssue(issue);
    setFormData({
      title: issue.title,
      description: issue.description || '',
      status: issue.status,
      priority: issue.priority,
      author_id: issue.author_id,
      milestone_id: issue.milestone_id || 0,
      parent_issue_id: issue.parent_issue_id || 0,
      label_ids: issue.labels.map(l => l.id),
      assignee_ids: issue.assignees.map(a => a.id),
    });
    setIsModalOpen(true);
  };

  const handleDelete = async (id: number) => {
    if (window.confirm('Are you sure you want to delete this issue?')) {
      try {
        await issueApi.delete(id);
        loadData();
      } catch (error) {
        console.error('Error deleting issue:', error);
      }
    }
  };

  const resetForm = () => {
    setFormData({
      title: '',
      description: '',
      status: 'open',
      priority: 'medium',
      author_id: authors.length > 0 ? authors[0].id : 0,
      milestone_id: 0,
      parent_issue_id: 0,
      label_ids: [],
      assignee_ids: [],
    });
  };

  const openCreateModal = () => {
    setEditingIssue(null);
    resetForm();
    setIsModalOpen(true);
  };

  const toggleLabel = (labelId: number) => {
    setFormData({
      ...formData,
      label_ids: formData.label_ids.includes(labelId)
        ? formData.label_ids.filter(id => id !== labelId)
        : [...formData.label_ids, labelId],
    });
  };

  const toggleAssignee = (assigneeId: number) => {
    setFormData({
      ...formData,
      assignee_ids: formData.assignee_ids.includes(assigneeId)
        ? formData.assignee_ids.filter(id => id !== assigneeId)
        : [...formData.assignee_ids, assigneeId],
    });
  };

  const getStatusBadgeClass = (status: string) => {
    return `badge badge-status-${status}`;
  };

  const getPriorityBadgeClass = (priority: string) => {
    return `badge badge-priority-${priority}`;
  };

  return (
    <div>
      <div className="page-header">
        <h1 className="page-title">Issues</h1>
        <button className="btn btn-primary" onClick={openCreateModal}>
          Create Issue
        </button>
      </div>

      <div className="table-container">
        <table className="table">
          <thead>
            <tr>
              <th>ID</th>
              <th>Title</th>
              <th>Author</th>
              <th>Status</th>
              <th>Priority</th>
              <th>Milestone</th>
              <th>Labels</th>
              <th>Assignees</th>
              <th>Created At</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {issues.map((issue) => (
              <React.Fragment key={issue.id}>
                <tr>
                  <td>{issue.id}</td>
                  <td>
                    <div>{issue.title}</div>
                    {issue.sub_issues && issue.sub_issues.length > 0 && (
                      <div className="sub-issues">
                        {issue.sub_issues.map(subIssue => (
                          <div key={subIssue.id} className="sub-issue-item">
                            #{subIssue.id} - {subIssue.title}
                          </div>
                        ))}
                      </div>
                    )}
                  </td>
                  <td>{issue.author.name}</td>
                  <td>
                    <span className={getStatusBadgeClass(issue.status)}>
                      {issue.status}
                    </span>
                  </td>
                  <td>
                    <span className={getPriorityBadgeClass(issue.priority)}>
                      {issue.priority}
                    </span>
                  </td>
                  <td>{issue.milestone?.title || '-'}</td>
                  <td>
                    {issue.labels.map(label => (
                      <span
                        key={label.id}
                        className="label-badge"
                        style={{ backgroundColor: label.color }}
                      >
                        {label.name}
                      </span>
                    ))}
                  </td>
                  <td>
                    {issue.assignees.map(assignee => (
                      <div key={assignee.id}>{assignee.name}</div>
                    ))}
                  </td>
                  <td>{new Date(issue.created_at).toLocaleDateString()}</td>
                  <td className="actions-cell">
                    <button className="btn btn-secondary btn-sm" onClick={() => handleEdit(issue)}>
                      Edit
                    </button>
                    <button className="btn btn-danger btn-sm" onClick={() => handleDelete(issue.id)}>
                      Delete
                    </button>
                  </td>
                </tr>
              </React.Fragment>
            ))}
          </tbody>
        </table>
      </div>

      {isModalOpen && (
        <div className="modal-overlay" onClick={() => setIsModalOpen(false)}>
          <div className="modal" onClick={(e) => e.stopPropagation()} style={{ maxWidth: '700px' }}>
            <div className="modal-header">
              <h2 className="modal-title">{editingIssue ? 'Edit Issue' : 'Create Issue'}</h2>
              <button className="modal-close" onClick={() => setIsModalOpen(false)}>×</button>
            </div>
            <form onSubmit={handleSubmit}>
              <div className="form-group">
                <label className="form-label">Title</label>
                <input
                  className="form-input"
                  type="text"
                  value={formData.title}
                  onChange={(e) => setFormData({ ...formData, title: e.target.value })}
                  required
                />
              </div>
              <div className="form-group">
                <label className="form-label">Description</label>
                <textarea
                  className="form-textarea"
                  value={formData.description}
                  onChange={(e) => setFormData({ ...formData, description: e.target.value })}
                />
              </div>
              <div className="form-group">
                <label className="form-label">Author</label>
                <select
                  className="form-select"
                  value={formData.author_id}
                  onChange={(e) => setFormData({ ...formData, author_id: parseInt(e.target.value) })}
                  required
                >
                  <option value={0}>Select Author</option>
                  {authors.map(author => (
                    <option key={author.id} value={author.id}>{author.name}</option>
                  ))}
                </select>
              </div>
              <div className="form-group">
                <label className="form-label">Status</label>
                <select
                  className="form-select"
                  value={formData.status}
                  onChange={(e) => setFormData({ ...formData, status: e.target.value })}
                >
                  <option value="open">Open</option>
                  <option value="in_progress">In Progress</option>
                  <option value="closed">Closed</option>
                </select>
              </div>
              <div className="form-group">
                <label className="form-label">Priority</label>
                <select
                  className="form-select"
                  value={formData.priority}
                  onChange={(e) => setFormData({ ...formData, priority: e.target.value })}
                >
                  <option value="low">Low</option>
                  <option value="medium">Medium</option>
                  <option value="high">High</option>
                </select>
              </div>
              <div className="form-group">
                <label className="form-label">Milestone</label>
                <select
                  className="form-select"
                  value={formData.milestone_id}
                  onChange={(e) => setFormData({ ...formData, milestone_id: parseInt(e.target.value) })}
                >
                  <option value={0}>None</option>
                  {milestones.map(milestone => (
                    <option key={milestone.id} value={milestone.id}>{milestone.title}</option>
                  ))}
                </select>
              </div>
              <div className="form-group">
                <label className="form-label">Parent Issue</label>
                <select
                  className="form-select"
                  value={formData.parent_issue_id}
                  onChange={(e) => setFormData({ ...formData, parent_issue_id: parseInt(e.target.value) })}
                >
                  <option value={0}>None</option>
                  {issues
                    .filter(issue => !editingIssue || issue.id !== editingIssue.id)
                    .map(issue => (
                      <option key={issue.id} value={issue.id}>#{issue.id} - {issue.title}</option>
                    ))}
                </select>
              </div>
              <div className="form-group">
                <label className="form-label">Labels</label>
                <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem' }}>
                  {labels.map(label => (
                    <label key={label.id} style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                      <input
                        type="checkbox"
                        checked={formData.label_ids.includes(label.id)}
                        onChange={() => toggleLabel(label.id)}
                      />
                      <span
                        className="label-badge"
                        style={{ backgroundColor: label.color }}
                      >
                        {label.name}
                      </span>
                    </label>
                  ))}
                </div>
              </div>
              <div className="form-group">
                <label className="form-label">Assignees</label>
                <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem' }}>
                  {assignees.map(assignee => (
                    <label key={assignee.id} style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                      <input
                        type="checkbox"
                        checked={formData.assignee_ids.includes(assignee.id)}
                        onChange={() => toggleAssignee(assignee.id)}
                      />
                      <span>{assignee.name}</span>
                    </label>
                  ))}
                </div>
              </div>
              <div className="form-actions">
                <button type="button" className="btn btn-secondary" onClick={() => setIsModalOpen(false)}>
                  Cancel
                </button>
                <button type="submit" className="btn btn-primary">
                  {editingIssue ? 'Update' : 'Create'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
};

export default Issues;

