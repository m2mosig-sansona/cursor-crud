# Issue Tracker CRUD Application

A full-stack CRUD application for managing milestones, issues, labels, authors, and assignees.

## Features

- **Users**: Manage authors and assignees
- **Milestones**: Track project milestones with due dates
- **Labels**: Organize issues with colored labels
- **Issues**: Create and manage issues with:
  - Sub-issues support
  - Multiple assignees
  - Multiple labels
  - Status tracking (open, closed, in_progress)
  - Milestone association

## Tech Stack

### Backend
- FastAPI (Python)
- SQLAlchemy (async)
- SQLite database
- Clean Architecture pattern

### Frontend
- React 18 with TypeScript
- Vite
- React Router
- Axios for API calls

## Project Structure

```
cursor-crud/
├── backend/
│   └── src/
│       └── app/
│           ├── domain/          # Domain entities and ports
│           ├── application/     # Use cases (commands/queries)
│           ├── infrastructure/  # Database adapters
│           ├── presentation/    # FastAPI routers
│           └── run.py           # Entry point
├── frontend/
│   └── src/
│       ├── features/            # Feature modules
│       ├── pages/                # Page components
│       ├── components/           # Reusable components
│       └── services/             # API services
└── README.md
```

## Setup

### Backend

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
```bash
# Copy the example file
cp .env.example .env

# Edit .env with your settings (optional, defaults are provided)
# DATABASE_URL=sqlite+aiosqlite:///./app.db
# HOST=0.0.0.0
# PORT=8000
# CORS_ORIGINS=http://localhost:5173,http://localhost:3000
# DEBUG=True
# SQL_ECHO=True
```

5. Run the server:

**Option 1: Using the main.py entry point (recommended)**
```bash
python main.py
```

**Option 2: Using uvicorn directly**
```bash
uvicorn main:app --reload
```

**Option 3: Using uvicorn with module path**
```bash
PYTHONPATH=src uvicorn src.app.run:app --reload
# On Windows: set PYTHONPATH=src && uvicorn src.app.run:app --reload
```

The API will be available at `http://localhost:8000` (or the port specified in `.env`)
API documentation at `http://localhost:8000/docs`

### Frontend

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Configure environment variables:
```bash
# Copy the example file
cp .env.example .env

# Edit .env with your settings (optional, defaults are provided)
# VITE_API_BASE_URL=http://localhost:8000
# VITE_API_PREFIX=/api/v1
# VITE_PORT=5173
```

4. Run the development server:
```bash
npm run dev
```

The app will be available at `http://localhost:5173` (or the port specified in `.env`)

## Environment Variables

### Backend (.env)

- `DATABASE_URL`: Database connection string (default: `sqlite+aiosqlite:///./app.db`)
- `HOST`: Server host (default: `0.0.0.0`)
- `PORT`: Server port (default: `8000`)
- `CORS_ORIGINS`: Comma-separated list of allowed CORS origins (default: `http://localhost:5173,http://localhost:3000`)
- `DEBUG`: Enable debug mode (default: `True`)
- `SQL_ECHO`: Enable SQL query logging (default: `True`)

### Frontend (.env)

- `VITE_API_BASE_URL`: Backend API base URL (default: `http://localhost:8000`)
- `VITE_API_PREFIX`: API prefix path (default: `/api/v1`)
- `VITE_PORT`: Frontend dev server port (default: `5173`)

**Note**: All frontend environment variables must be prefixed with `VITE_` to be accessible in the browser.

## API Endpoints

### Users
- `GET /api/v1/users` - List all users
- `GET /api/v1/users/{id}` - Get user by ID
- `POST /api/v1/users` - Create user
- `PUT /api/v1/users/{id}` - Update user
- `DELETE /api/v1/users/{id}` - Delete user

### Milestones
- `GET /api/v1/milestones` - List all milestones
- `GET /api/v1/milestones/{id}` - Get milestone by ID
- `POST /api/v1/milestones` - Create milestone
- `PUT /api/v1/milestones/{id}` - Update milestone
- `DELETE /api/v1/milestones/{id}` - Delete milestone

### Labels
- `GET /api/v1/labels` - List all labels
- `GET /api/v1/labels/{id}` - Get label by ID
- `POST /api/v1/labels` - Create label
- `PUT /api/v1/labels/{id}` - Update label
- `DELETE /api/v1/labels/{id}` - Delete label

### Issues
- `GET /api/v1/issues` - List all issues
- `GET /api/v1/issues/{id}` - Get issue by ID
- `POST /api/v1/issues` - Create issue
- `PUT /api/v1/issues/{id}` - Update issue
- `DELETE /api/v1/issues/{id}` - Delete issue
- `POST /api/v1/issues/{id}/assignees/{user_id}` - Add assignee
- `DELETE /api/v1/issues/{id}/assignees/{user_id}` - Remove assignee
- `POST /api/v1/issues/{id}/labels/{label_id}` - Add label
- `DELETE /api/v1/issues/{id}/labels/{label_id}` - Remove label

## Testing

### Running Tests

```bash
cd backend
source venv/bin/activate
pytest
```

### Test Structure

- **Unit Tests** (`tests/unit/`): Test domain entities and business logic
- **Integration Tests** (`tests/integration/`): Test API endpoints and repository implementations

### Running Specific Tests

```bash
# Run all tests
pytest

# Run only unit tests
pytest tests/unit/

# Run only integration tests
pytest tests/integration/

# Run with coverage
pytest --cov=src/app --cov-report=html
```

## Architecture

The application follows Clean Architecture principles:

1. **Domain Layer**: Pure business logic, entities, and interfaces
2. **Application Layer**: Use cases (commands/queries) and DTOs
3. **Infrastructure Layer**: Database implementations and adapters
4. **Presentation Layer**: FastAPI routers and HTTP handlers

This ensures separation of concerns and testability.

## Docker Deployment

### Production Deployment

Build and run with Docker Compose:

```bash
# Build and start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

The application will be available at:
- Frontend: `http://localhost`
- Backend API: `http://localhost:8000`
- API Docs: `http://localhost:8000/docs`

### Development with Docker

For development with hot-reload:

```bash
# Build and start dev services
docker-compose -f docker-compose.dev.yml up -d

# View logs
docker-compose -f docker-compose.dev.yml logs -f

# Stop services
docker-compose -f docker-compose.dev.yml down
```

Development URLs:
- Frontend: `http://localhost:5173`
- Backend API: `http://localhost:8000`

### Docker Services

- **backend**: FastAPI application running on port 8000
- **frontend**: React application served by Nginx on port 80

### Quick Start with Make

```bash
# Production
make build    # Build images
make up       # Start services
make logs     # View logs
make down     # Stop services

# Development
make dev-up   # Start dev services with hot-reload
make dev-logs # View dev logs
make dev-down # Stop dev services
```

### Environment Variables

The docker-compose.yml uses environment variables. You can override them by:
1. Editing `docker-compose.yml` directly
2. Creating a `.env` file in the project root
3. Using environment variables in your shell

### Database Persistence

**SQLite (default)**: The database file is stored in a Docker volume (`backend_db`), so data persists across container restarts.

**PostgreSQL (production)**: Use `docker-compose.prod.yml` for PostgreSQL:
```bash
docker-compose -f docker-compose.prod.yml up -d
```

### Docker Files

- `docker-compose.yml` - Production with SQLite
- `docker-compose.dev.yml` - Development with hot-reload
- `docker-compose.prod.yml` - Production with PostgreSQL
- `backend/Dockerfile` - Production backend image
- `backend/Dockerfile.dev` - Development backend image
- `frontend/Dockerfile` - Production frontend image (Nginx)
- `frontend/Dockerfile.dev` - Development frontend image (Vite)
