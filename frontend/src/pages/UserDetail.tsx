import { useParams, Link } from 'react-router-dom';
import { useUser } from '@/features/users';
import './Detail.css';

export function UserDetail() {
  const { id } = useParams<{ id: string }>();
  const { user, loading, error } = useUser(id || '');

  if (loading) return <div>Loading...</div>;
  if (error || !user) return <div>Error: {error?.message || 'User not found'}</div>;

  return (
    <div className="detail-page">
      <Link to="/users" className="back-link">← Back to Users</Link>
      <div className="detail-card">
        <div className="detail-header">
          <h1>{user.username}</h1>
          <Link to={`/users/${id}/edit`} className="btn btn-primary">Edit</Link>
        </div>
        <div className="detail-info">
          <p><strong>Email:</strong> {user.email}</p>
          {user.full_name && <p><strong>Full Name:</strong> {user.full_name}</p>}
        </div>
      </div>
    </div>
  );
}
