import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { labelService } from '@/features/labels/services/labelService';
import { Label } from '@/features/labels/types/label.types';
import './Form.css';

export function EditLabel() {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);
  const [loadingData, setLoadingData] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [label, setLabel] = useState<Label | null>(null);
  const [formData, setFormData] = useState({
    name: '',
    color: '#FF5733',
    description: '',
  });

  useEffect(() => {
    const fetchLabel = async () => {
      if (!id) return;
      try {
        const data = await labelService.getById(id);
        setLabel(data);
        setFormData({
          name: data.name,
          color: data.color,
          description: data.description || '',
        });
      } catch (err) {
        console.error('Failed to fetch label', err);
      } finally {
        setLoadingData(false);
      }
    };
    fetchLabel();
  }, [id]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!id) return;
    
    setLoading(true);
    setError(null);
    
    try {
      await labelService.update(id, {
        name: formData.name,
        color: formData.color,
        description: formData.description || null,
      });
      navigate(`/labels/${id}`);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to update label');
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

  if (loadingData) return <div>Loading...</div>;
  if (!label) return <div>Label not found</div>;

  return (
    <div className="form-page">
      <h1>Edit Label</h1>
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
            {loading ? 'Updating...' : 'Update Label'}
          </button>
          <button
            type="button"
            className="btn btn-secondary"
            onClick={() => navigate(`/labels/${id}`)}
          >
            Cancel
          </button>
        </div>
      </form>
    </div>
  );
}
