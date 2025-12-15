import { useParams, Link } from 'react-router-dom';
import { labelService } from '@/features/labels/services/labelService';
import { Label } from '@/features/labels/types/label.types';
import { useEffect, useState } from 'react';
import './Detail.css';

export function LabelDetail() {
  const { id } = useParams<{ id: string }>();
  const [label, setLabel] = useState<Label | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchLabel = async () => {
      if (!id) return;
      try {
        const data = await labelService.getById(id);
        setLabel(data);
      } catch (err) {
        console.error('Failed to fetch label', err);
      } finally {
        setLoading(false);
      }
    };
    fetchLabel();
  }, [id]);

  if (loading) return <div>Loading...</div>;
  if (!label) return <div>Label not found</div>;

  return (
    <div className="detail-page">
      <Link to="/labels" className="back-link">← Back to Labels</Link>
      <div className="detail-card">
        <div className="detail-header">
          <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
            <span className="label-color" style={{ backgroundColor: label.color, width: '40px', height: '40px', borderRadius: '4px' }}></span>
            <h1>{label.name}</h1>
          </div>
          <Link to={`/labels/${id}/edit`} className="btn btn-primary">Edit</Link>
        </div>
        <div className="detail-info">
          <p><strong>Color:</strong> {label.color}</p>
          {label.description && <p><strong>Description:</strong> {label.description}</p>}
        </div>
      </div>
    </div>
  );
}
