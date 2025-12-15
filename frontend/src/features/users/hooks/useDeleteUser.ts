import { useState } from 'react';
import { userService } from '../services/userService';

export function useDeleteUser() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<Error | null>(null);

  const deleteUser = async (id: string) => {
    try {
      setLoading(true);
      setError(null);
      await userService.delete(id);
    } catch (err) {
      const error = err instanceof Error ? err : new Error('Failed to delete user');
      setError(error);
      throw error;
    } finally {
      setLoading(false);
    }
  };

  return { deleteUser, loading, error };
}
