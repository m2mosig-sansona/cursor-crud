import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { useUser, useUpdateUser } from '@/features/users';
import './Form.css';

export function EditUser() {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const { user, loading: loadingUser } = useUser(id || '');
  const { updateUser, loading, error } = useUpdateUser();
  const [formData, setFormData] = useState({
    username: '',
    email: '',
    full_name: '',
  });

  useEffect(() => {
    if (user) {
      setFormData({
        username: user.username,
        email: user.email,
        full_name: user.full_name || '',
      });
    }
  }, [user]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!id) return;
    
    try {
      await updateUser(id, {
        username: formData.username,
        email: formData.email,
        full_name: formData.full_name || null,
      });
      navigate(`/users/${id}`);
    } catch (err) {
      console.error('Failed to update user:', err);
    }
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  if (loadingUser) return <div>Loading...</div>;
  if (!user) return <div>User not found</div>;

  return (
    <div className="form-page">
      <h1>Edit User</h1>
      <form onSubmit={handleSubmit} className="form">
        {error && <div className="error-message">{error.message}</div>}
        
        <div className="form-group">
          <label htmlFor="username">Username *</label>
          <input
            type="text"
            id="username"
            name="username"
            value={formData.username}
            onChange={handleChange}
            required
            minLength={3}
          />
        </div>

        <div className="form-group">
          <label htmlFor="email">Email *</label>
          <input
            type="email"
            id="email"
            name="email"
            value={formData.email}
            onChange={handleChange}
            required
          />
        </div>

        <div className="form-group">
          <label htmlFor="full_name">Full Name</label>
          <input
            type="text"
            id="full_name"
            name="full_name"
            value={formData.full_name}
            onChange={handleChange}
          />
        </div>

        <div className="form-actions">
          <button type="submit" className="btn btn-primary" disabled={loading}>
            {loading ? 'Updating...' : 'Update User'}
          </button>
          <button
            type="button"
            className="btn btn-secondary"
            onClick={() => navigate(`/users/${id}`)}
          >
            Cancel
          </button>
        </div>
      </form>
    </div>
  );
}
