import { useParams, Link } from 'react-router-dom';
import { milestoneService } from '@/features/milestones/services/milestoneService';
import { Milestone } from '@/features/milestones/types/milestone.types';
import { useEffect, useState } from 'react';
import './Detail.css';

export function MilestoneDetail() {
  const { id } = useParams<{ id: string }>();
  const [milestone, setMilestone] = useState<Milestone | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchMilestone = async () => {
      if (!id) return;
      try {
        const data = await milestoneService.getById(id);
        setMilestone(data);
      } catch (err) {
        console.error('Failed to fetch milestone', err);
      } finally {
        setLoading(false);
      }
    };
    fetchMilestone();
  }, [id]);

  if (loading) return <div>Loading...</div>;
  if (!milestone) return <div>Milestone not found</div>;

  return (
    <div className="detail-page">
      <Link to="/milestones" className="back-link">← Back to Milestones</Link>
      <div className="detail-card">
        <div className="detail-header">
          <h1>{milestone.title}</h1>
          <Link to={`/milestones/${id}/edit`} className="btn btn-primary">Edit</Link>
        </div>
        <div className="detail-info">
          {milestone.description && <p><strong>Description:</strong> {milestone.description}</p>}
          {milestone.due_date && <p><strong>Due Date:</strong> {new Date(milestone.due_date).toLocaleDateString()}</p>}
          <p><strong>Status:</strong> <span className={milestone.is_completed ? 'completed' : 'open'}>{milestone.is_completed ? 'Completed' : 'Open'}</span></p>
        </div>
      </div>
    </div>
  );
}
