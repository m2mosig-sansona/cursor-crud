# CRUD Application

A full-stack CRUD application for managing milestones, issues, labels, authors, and assignees. Built with FastAPI (backend) and React with TypeScript (frontend).

## Features

- **Milestones**: Create, read, update, and delete milestones with due dates
- **Issues**: Manage issues with status, priority, labels, assignees, and sub-issues
- **Labels**: Create and manage labels with custom colors
- **Authors**: Manage issue authors
- **Assignees**: Manage issue assignees
- **Sub-issues**: Create hierarchical issue structures

## Tech Stack

### Backend
- FastAPI
- SQLAlchemy (ORM)
- SQLite (database)
- Pydantic (data validation)

### Frontend
- React 18
- TypeScript
- Vite
- React Router
- Axios

## Project Structure

```
cursor-crud/
├── backend/
│   ├── main.py          # FastAPI application and routes
│   ├── models.py        # SQLAlchemy models
│   ├── schemas.py       # Pydantic schemas
│   ├── database.py      # Database configuration
│   └── requirements.txt # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── components/  # React components
│   │   ├── api.ts       # API client
│   │   ├── types.ts     # TypeScript types
│   │   ├── App.tsx      # Main app component
│   │   └── main.tsx     # Entry point
│   ├── package.json     # Node dependencies
│   └── vite.config.ts   # Vite configuration
└── README.md
```

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the backend server:
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`
API documentation (Swagger UI) will be available at `http://localhost:8000/docs`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

## Usage

1. Start the backend server first (port 8000)
2. Start the frontend server (port 3000)
3. Open your browser and navigate to `http://localhost:3000`
4. Use the navigation bar to access different sections:
   - **Issues**: Create and manage issues with labels, assignees, and sub-issues
   - **Milestones**: Create milestones and assign them to issues
   - **Labels**: Create labels with custom colors
   - **Authors**: Manage authors who create issues
   - **Assignees**: Manage assignees who work on issues

## API Endpoints

### Milestones
- `GET /api/milestones` - Get all milestones
- `GET /api/milestones/{id}` - Get a specific milestone
- `POST /api/milestones` - Create a milestone
- `PUT /api/milestones/{id}` - Update a milestone
- `DELETE /api/milestones/{id}` - Delete a milestone

### Issues
- `GET /api/issues` - Get all issues
- `GET /api/issues/{id}` - Get a specific issue
- `POST /api/issues` - Create an issue
- `PUT /api/issues/{id}` - Update an issue
- `DELETE /api/issues/{id}` - Delete an issue
- `GET /api/issues/{id}/sub-issues` - Get sub-issues of an issue

### Labels
- `GET /api/labels` - Get all labels
- `GET /api/labels/{id}` - Get a specific label
- `POST /api/labels` - Create a label
- `PUT /api/labels/{id}` - Update a label
- `DELETE /api/labels/{id}` - Delete a label

### Authors
- `GET /api/authors` - Get all authors
- `GET /api/authors/{id}` - Get a specific author
- `POST /api/authors` - Create an author
- `PUT /api/authors/{id}` - Update an author
- `DELETE /api/authors/{id}` - Delete an author

### Assignees
- `GET /api/assignees` - Get all assignees
- `GET /api/assignees/{id}` - Get a specific assignee
- `POST /api/assignees` - Create an assignee
- `PUT /api/assignees/{id}` - Update an assignee
- `DELETE /api/assignees/{id}` - Delete an assignee

## Database

The application uses SQLite by default. The database file (`crud_app.db`) will be created automatically in the backend directory when you first run the application.

## License

MIT

