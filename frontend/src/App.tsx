import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import Milestones from './components/Milestones';
import Issues from './components/Issues';
import Labels from './components/Labels';
import Authors from './components/Authors';
import Assignees from './components/Assignees';
import './App.css';

function App() {
  return (
    <Router>
      <div className="app">
        <nav className="navbar">
          <div className="nav-container">
            <h1 className="nav-title">CRUD Application</h1>
            <div className="nav-links">
              <Link to="/issues" className="nav-link">Issues</Link>
              <Link to="/milestones" className="nav-link">Milestones</Link>
              <Link to="/labels" className="nav-link">Labels</Link>
              <Link to="/authors" className="nav-link">Authors</Link>
              <Link to="/assignees" className="nav-link">Assignees</Link>
            </div>
          </div>
        </nav>
        <main className="main-content">
          <Routes>
            <Route path="/" element={<Issues />} />
            <Route path="/issues" element={<Issues />} />
            <Route path="/milestones" element={<Milestones />} />
            <Route path="/labels" element={<Labels />} />
            <Route path="/authors" element={<Authors />} />
            <Route path="/assignees" element={<Assignees />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;

