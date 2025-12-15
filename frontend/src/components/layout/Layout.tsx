import { Link } from 'react-router-dom';
import './Layout.css';

interface LayoutProps {
  children: React.ReactNode;
}

export function Layout({ children }: LayoutProps) {
  return (
    <div className="layout">
      <header className="header">
        <h1>Issue Tracker</h1>
        <nav className="nav">
          <Link to="/">Home</Link>
          <Link to="/users">Users</Link>
          <Link to="/milestones">Milestones</Link>
          <Link to="/labels">Labels</Link>
          <Link to="/issues">Issues</Link>
        </nav>
      </header>
      <main className="main">
        {children}
      </main>
    </div>
  );
}
