import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useCreateUser } from '@/features/users';
import './Form.css';

export function CreateUser() {
  const navigate = useNavigate();
  const { createUser, loading, error } = useCreateUser();
  const [formData, setFormData] = useState({
    username: '',
    email: '',
    full_name: '',
  });

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      await createUser({
        username: formData.username,
        email: formData.email,
        full_name: formData.full_name || null,
      });
      navigate('/users');
    } catch (err) {
      // Error is handled by the hook
      console.error('Failed to create user:', err);
    }
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  return (
    <div className="form-page">
      <h1>Create User</h1>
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
            {loading ? 'Creating...' : 'Create User'}
          </button>
          <button
            type="button"
            className="btn btn-secondary"
            onClick={() => navigate('/users')}
          >
            Cancel
          </button>
        </div>
      </form>
    </div>
  );
}
