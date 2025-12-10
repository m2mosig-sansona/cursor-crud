import React, { useState, useEffect } from 'react';
import { labelApi } from '../api';
import { Label } from '../types';

const Labels: React.FC = () => {
  const [labels, setLabels] = useState<Label[]>([]);
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [editingLabel, setEditingLabel] = useState<Label | null>(null);
  const [formData, setFormData] = useState({ name: '', color: '#000000', description: '' });

  useEffect(() => {
    loadLabels();
  }, []);

  const loadLabels = async () => {
    try {
      const response = await labelApi.getAll();
      setLabels(response.data);
    } catch (error) {
      console.error('Error loading labels:', error);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      if (editingLabel) {
        await labelApi.update(editingLabel.id, formData);
      } else {
        await labelApi.create(formData);
      }
      setIsModalOpen(false);
      setEditingLabel(null);
      setFormData({ name: '', color: '#000000', description: '' });
      loadLabels();
    } catch (error) {
      console.error('Error saving label:', error);
    }
  };

  const handleEdit = (label: Label) => {
    setEditingLabel(label);
    setFormData({
      name: label.name,
      color: label.color,
      description: label.description || '',
    });
    setIsModalOpen(true);
  };

  const handleDelete = async (id: number) => {
    if (window.confirm('Are you sure you want to delete this label?')) {
      try {
        await labelApi.delete(id);
        loadLabels();
      } catch (error) {
        console.error('Error deleting label:', error);
      }
    }
  };

  const openCreateModal = () => {
    setEditingLabel(null);
    setFormData({ name: '', color: '#000000', description: '' });
    setIsModalOpen(true);
  };

  return (
    <div>
      <div className="page-header">
        <h1 className="page-title">Labels</h1>
        <button className="btn btn-primary" onClick={openCreateModal}>
          Create Label
        </button>
      </div>

      <div className="table-container">
        <table className="table">
          <thead>
            <tr>
              <th>ID</th>
              <th>Name</th>
              <th>Color</th>
              <th>Description</th>
              <th>Created At</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {labels.map((label) => (
              <tr key={label.id}>
                <td>{label.id}</td>
                <td>{label.name}</td>
                <td>
                  <span
                    className="label-badge"
                    style={{ backgroundColor: label.color }}
                  >
                    {label.color}
                  </span>
                </td>
                <td>{label.description || '-'}</td>
                <td>{new Date(label.created_at).toLocaleDateString()}</td>
                <td className="actions-cell">
                  <button className="btn btn-secondary btn-sm" onClick={() => handleEdit(label)}>
                    Edit
                  </button>
                  <button className="btn btn-danger btn-sm" onClick={() => handleDelete(label.id)}>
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
              <h2 className="modal-title">{editingLabel ? 'Edit Label' : 'Create Label'}</h2>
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
                <label className="form-label">Color</label>
                <input
                  className="form-input"
                  type="color"
                  value={formData.color}
                  onChange={(e) => setFormData({ ...formData, color: e.target.value })}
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
              <div className="form-actions">
                <button type="button" className="btn btn-secondary" onClick={() => setIsModalOpen(false)}>
                  Cancel
                </button>
                <button type="submit" className="btn btn-primary">
                  {editingLabel ? 'Update' : 'Create'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
};

export default Labels;

