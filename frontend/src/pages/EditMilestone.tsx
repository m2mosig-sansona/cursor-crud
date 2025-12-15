import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { milestoneService } from '@/features/milestones/services/milestoneService';
import { Milestone } from '@/features/milestones/types/milestone.types';
import './Form.css';

export function EditMilestone() {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);
  const [loadingData, setLoadingData] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [milestone, setMilestone] = useState<Milestone | null>(null);
  const [formData, setFormData] = useState({
    title: '',
    description: '',
    due_date: '',
    is_completed: false,
  });

  useEffect(() => {
    const fetchMilestone = async () => {
      if (!id) return;
      try {
        const data = await milestoneService.getById(id);
        setMilestone(data);
        setFormData({
          title: data.title,
          description: data.description || '',
          due_date: data.due_date ? new Date(data.due_date).toISOString().slice(0, 16) : '',
          is_completed: data.is_completed,
        });
      } catch (err) {
        console.error('Failed to fetch milestone', err);
      } finally {
        setLoadingData(false);
      }
    };
    fetchMilestone();
  }, [id]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!id) return;
    
    setLoading(true);
    setError(null);
    
    try {
      await milestoneService.update(id, {
        title: formData.title,
        description: formData.description || null,
        due_date: formData.due_date ? new Date(formData.due_date).toISOString() : null,
        is_completed: formData.is_completed,
      });
      navigate(`/milestones/${id}`);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to update milestone');
    } finally {
      setLoading(false);
    }
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    const value = e.target.type === 'checkbox' 
      ? (e.target as HTMLInputElement).checked 
      : e.target.value;
    setFormData({
      ...formData,
      [e.target.name]: value,
    });
  };

  if (loadingData) return <div>Loading...</div>;
  if (!milestone) return <div>Milestone not found</div>;

  return (
    <div className="form-page">
      <h1>Edit Milestone</h1>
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
            rows={4}
          />
        </div>

        <div className="form-group">
          <label htmlFor="due_date">Due Date</label>
          <input
            type="datetime-local"
            id="due_date"
            name="due_date"
            value={formData.due_date}
            onChange={handleChange}
          />
        </div>

        <div className="form-group">
          <label style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <input
              type="checkbox"
              name="is_completed"
              checked={formData.is_completed}
              onChange={handleChange}
            />
            Completed
          </label>
        </div>

        <div className="form-actions">
          <button type="submit" className="btn btn-primary" disabled={loading}>
            {loading ? 'Updating...' : 'Update Milestone'}
          </button>
          <button
            type="button"
            className="btn btn-secondary"
            onClick={() => navigate(`/milestones/${id}`)}
          >
            Cancel
          </button>
        </div>
      </form>
    </div>
  );
}
