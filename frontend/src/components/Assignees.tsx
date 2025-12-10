import React, { useState, useEffect } from 'react';
import { assigneeApi } from '../api';
import { Assignee } from '../types';

const Assignees: React.FC = () => {
  const [assignees, setAssignees] = useState<Assignee[]>([]);
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [editingAssignee, setEditingAssignee] = useState<Assignee | null>(null);
  const [formData, setFormData] = useState({ name: '', email: '' });

  useEffect(() => {
    loadAssignees();
  }, []);

  const loadAssignees = async () => {
    try {
      const response = await assigneeApi.getAll();
      setAssignees(response.data);
    } catch (error) {
      console.error('Error loading assignees:', error);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      if (editingAssignee) {
        await assigneeApi.update(editingAssignee.id, formData);
      } else {
        await assigneeApi.create(formData);
      }
      setIsModalOpen(false);
      setEditingAssignee(null);
      setFormData({ name: '', email: '' });
      loadAssignees();
    } catch (error) {
      console.error('Error saving assignee:', error);
    }
  };

  const handleEdit = (assignee: Assignee) => {
    setEditingAssignee(assignee);
    setFormData({
      name: assignee.name,
      email: assignee.email,
    });
    setIsModalOpen(true);
  };

  const handleDelete = async (id: number) => {
    if (window.confirm('Are you sure you want to delete this assignee?')) {
      try {
        await assigneeApi.delete(id);
        loadAssignees();
      } catch (error) {
        console.error('Error deleting assignee:', error);
      }
    }
  };

  const openCreateModal = () => {
    setEditingAssignee(null);
    setFormData({ name: '', email: '' });
    setIsModalOpen(true);
  };

  return (
    <div>
      <div className="page-header">
        <h1 className="page-title">Assignees</h1>
        <button className="btn btn-primary" onClick={openCreateModal}>
          Create Assignee
        </button>
      </div>

      <div className="table-container">
        <table className="table">
          <thead>
            <tr>
              <th>ID</th>
              <th>Name</th>
              <th>Email</th>
              <th>Created At</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {assignees.map((assignee) => (
              <tr key={assignee.id}>
                <td>{assignee.id}</td>
                <td>{assignee.name}</td>
                <td>{assignee.email}</td>
                <td>{new Date(assignee.created_at).toLocaleDateString()}</td>
                <td className="actions-cell">
                  <button className="btn btn-secondary btn-sm" onClick={() => handleEdit(assignee)}>
                    Edit
                  </button>
                  <button className="btn btn-danger btn-sm" onClick={() => handleDelete(assignee.id)}>
                    Delete
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {isModalOpen && (
        <div className="modal-overlay" onClick={() => setIsModalOpen(false)}>
          <div className="modal" onClick={(e) => e.stopPropagation()}>
            <div className="modal-header">
              <h2 className="modal-title">{editingAssignee ? 'Edit Assignee' : 'Create Assignee'}</h2>
              <button className="modal-close" onClick={() => setIsModalOpen(false)}>×</button>
            </div>
            <form onSubmit={handleSubmit}>
              <div className="form-group">
                <label className="form-label">Name</label>
                <input
                  className="form-input"
                  type="text"
                  value={formData.name}
                  onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                  required
                />
              </div>
              <div className="form-group">
                <label className="form-label">Email</label>
                <input
                  className="form-input"
                  type="email"
                  value={formData.email}
                  onChange={(e) => setFormData({ ...formData, email: e.target.value })}
                  required
                />
              </div>
              <div className="form-actions">
                <button type="button" className="btn btn-secondary" onClick={() => setIsModalOpen(false)}>
                  Cancel
                </button>
                <button type="submit" className="btn btn-primary">
                  {editingAssignee ? 'Update' : 'Create'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
};

export default Assignees;

