import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useUsers } from '@/features/users';
import { useDeleteUser } from '@/features/users';
import './Users.css';

export function Users() {
  const { users, loading, error } = useUsers();
  const { deleteUser } = useDeleteUser();
  const navigate = useNavigate();
  const [deletingId, setDeletingId] = useState<string | null>(null);

  const handleDelete = async (id: string) => {
    if (!confirm('Are you sure you want to delete this user?')) return;
    try {
      setDeletingId(id);
      await deleteUser(id);
      navigate('/users');
      window.location.reload();
    } catch (err) {
      alert('Failed to delete user');
    } finally {
      setDeletingId(null);
    }
  };

  if (loading) return <div>Loading...</div>;
  if (error) return <div>Error: {error.message}</div>;

  return (
    <div className="users-page">
      <div className="page-header">
        <h1>Users</h1>
        <Link to="/users/new" className="btn btn-primary">Create User</Link>
      </div>
      <div className="users-list">
        {users.map((user) => (
          <div key={user.id} className="user-card">
            <div className="user-info">
              <h3>{user.username}</h3>
              <p>{user.email}</p>
              {user.full_name && <p className="full-name">{user.full_name}</p>}
            </div>
            <div className="user-actions">
              <Link to={`/users/${user.id}`} className="btn btn-secondary">View</Link>
              <button
                onClick={() => handleDelete(user.id)}
                disabled={deletingId === user.id}
                className="btn btn-danger"
              >
                {deletingId === user.id ? 'Deleting...' : 'Delete'}
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
