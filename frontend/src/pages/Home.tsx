import { Link } from 'react-router-dom';
import './Home.css';

export function Home() {
  return (
    <div className="home">
      <h1>Welcome to Issue Tracker</h1>
      <p>Manage your milestones, issues, labels, and team members.</p>
      <div className="home-links">
        <Link to="/users" className="card">
          <h2>Users</h2>
          <p>Manage authors and assignees</p>
        </Link>
        <Link to="/milestones" className="card">
          <h2>Milestones</h2>
          <p>Track project milestones</p>
        </Link>
        <Link to="/labels" className="card">
          <h2>Labels</h2>
          <p>Organize with labels</p>
        </Link>
        <Link to="/issues" className="card">
          <h2>Issues</h2>
          <p>Create and manage issues</p>
        </Link>
      </div>
    </div>
  );
}
