import { useState } from 'react';
import { userService } from '../services/userService';
import { UpdateUserDto } from '../types/user.types';

export function useUpdateUser() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<Error | null>(null);

  const updateUser = async (id: string, data: UpdateUserDto) => {
    try {
      setLoading(true);
      setError(null);
      return await userService.update(id, data);
    } catch (err: any) {
      const errorMessage = err.response?.data?.detail || err.message || 'Failed to update user';
      const error = new Error(errorMessage);
      setError(error);
      throw error;
    } finally {
      setLoading(false);
    }
  };

  return { updateUser, loading, error };
}
