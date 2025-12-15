import { useState } from 'react';
import { userService } from '../services/userService';
import { CreateUserDto } from '../types/user.types';

export function useCreateUser() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<Error | null>(null);

  const createUser = async (data: CreateUserDto) => {
    try {
      setLoading(true);
      setError(null);
      return await userService.create(data);
    } catch (err: any) {
      const errorMessage = err.response?.data?.detail || err.message || 'Failed to create user';
      const error = new Error(errorMessage);
      setError(error);
      throw error;
    } finally {
      setLoading(false);
    }
  };

  return { createUser, loading, error };
}
