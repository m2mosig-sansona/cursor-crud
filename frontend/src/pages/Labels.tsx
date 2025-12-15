import { Link } from 'react-router-dom';
import { labelService } from '@/features/labels/services/labelService';
import { Label } from '@/features/labels/types/label.types';
import { useEffect, useState } from 'react';
import './List.css';

export function Labels() {
  const [labels, setLabels] = useState<Label[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchLabels = async () => {
      try {
        const data = await labelService.getAll();
        setLabels(data);
      } catch (err) {
        console.error('Failed to fetch labels', err);
      } finally {
        setLoading(false);
      }
    };
    fetchLabels();
  }, []);

  if (loading) return <div>Loading...</div>;

  return (
    <div className="list-page">
      <div className="page-header">
        <h1>Labels</h1>
        <Link to="/labels/new" className="btn btn-primary">Create Label</Link>
      </div>
      <div className="list">
        {labels.map((label) => (
          <div key={label.id} className="card">
            <div className="card-info">
              <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                <span className="label-color" style={{ backgroundColor: label.color }}></span>
                <h3>{label.name}</h3>
              </div>
              {label.description && <p>{label.description}</p>}
            </div>
            <Link to={`/labels/${label.id}`} className="btn btn-secondary">View</Link>
          </div>
        ))}
      </div>
    </div>
  );
}
