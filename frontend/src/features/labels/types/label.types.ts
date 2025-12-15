export interface Label {
  id: string;
  name: string;
  color: string;
  description: string | null;
}

export interface CreateLabelDto {
  name: string;
  color: string;
  description?: string | null;
}

export interface UpdateLabelDto {
  name?: string;
  color?: string;
  description?: string | null;
}
