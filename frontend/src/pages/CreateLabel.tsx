import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { labelService } from '@/features/labels/services/labelService';
import './Form.css';

export function CreateLabel() {
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [formData, setFormData] = useState({
    name: '',
    color: '#FF5733',
    description: '',
  });

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    
    try {
      await labelService.create({
        name: formData.name,
        color: formData.color,
        description: formData.description || null,
      });
      navigate('/labels');
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to create label');
    } finally {
      setLoading(false);
    }
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  return (
    <div className="form-page">
      <h1>Create Label</h1>
      <form onSubmit={handleSubmit} className="form">
        {error && <div className="error-message">{error}</div>}
        
        <div className="form-group">
          <label htmlFor="name">Name *</label>
          <input
            type="text"
            id="name"
            name="name"
            value={formData.name}
            onChange={handleChange}
            required
          />
        </div>

        <div className="form-group">
          <label htmlFor="color">Color *</label>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <input
              type="color"
              id="color"
              name="color"
              value={formData.color}
              onChange={handleChange}
              required
            />
            <input
              type="text"
              value={formData.color}
              onChange={handleChange}
              name="color"
              pattern="^#[0-9A-Fa-f]{6}$"
              placeholder="#FF5733"
              style={{ flex: 1 }}
            />
          </div>
        </div>

        <div className="form-group">
          <label htmlFor="description">Description</label>
          <textarea
            id="description"
            name="description"
            value={formData.description}
            onChange={handleChange}
            rows={4}
          />
        </div>

        <div className="form-actions">
          <button type="submit" className="btn btn-primary" disabled={loading}>
            {loading ? 'Creating...' : 'Create Label'}
          </button>
          <button
            type="button"
            className="btn btn-secondary"
            onClick={() => navigate('/labels')}
          >
            Cancel
          </button>
        </div>
      </form>
    </div>
  );
}
