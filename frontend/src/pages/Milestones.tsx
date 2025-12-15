import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { milestoneService } from '@/features/milestones/services/milestoneService';
import { Milestone } from '@/features/milestones/types/milestone.types';
import { useEffect } from 'react';
import './List.css';

export function Milestones() {
  const [milestones, setMilestones] = useState<Milestone[]>([]);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  useEffect(() => {
    const fetchMilestones = async () => {
      try {
        const data = await milestoneService.getAll();
        setMilestones(data);
      } catch (err) {
        console.error('Failed to fetch milestones', err);
      } finally {
        setLoading(false);
      }
    };
    fetchMilestones();
  }, []);

  if (loading) return <div>Loading...</div>;

  return (
    <div className="list-page">
      <div className="page-header">
        <h1>Milestones</h1>
        <Link to="/milestones/new" className="btn btn-primary">Create Milestone</Link>
      </div>
      <div className="list">
        {milestones.map((milestone) => (
          <div key={milestone.id} className="card">
            <div className="card-info">
              <h3>{milestone.title}</h3>
              {milestone.description && <p>{milestone.description}</p>}
              {milestone.due_date && <p className="meta">Due: {new Date(milestone.due_date).toLocaleDateString()}</p>}
              <span className={`status ${milestone.is_completed ? 'completed' : 'open'}`}>
                {milestone.is_completed ? 'Completed' : 'Open'}
              </span>
            </div>
            <Link to={`/milestones/${milestone.id}`} className="btn btn-secondary">View</Link>
          </div>
        ))}
      </div>
    </div>
  );
}
