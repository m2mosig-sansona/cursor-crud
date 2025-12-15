export interface User {
  id: string;
  username: string;
  email: string;
  full_name: string | null;
}

export interface CreateUserDto {
  username: string;
  email: string;
  full_name?: string | null;
}

export interface UpdateUserDto {
  username?: string;
  email?: string;
  full_name?: string | null;
}
