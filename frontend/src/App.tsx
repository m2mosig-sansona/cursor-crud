import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { Users } from './pages/Users';
import { UserDetail } from './pages/UserDetail';
import { CreateUser } from './pages/CreateUser';
import { EditUser } from './pages/EditUser';
import { Milestones } from './pages/Milestones';
import { MilestoneDetail } from './pages/MilestoneDetail';
import { CreateMilestone } from './pages/CreateMilestone';
import { EditMilestone } from './pages/EditMilestone';
import { Labels } from './pages/Labels';
import { LabelDetail } from './pages/LabelDetail';
import { CreateLabel } from './pages/CreateLabel';
import { EditLabel } from './pages/EditLabel';
import { Issues } from './pages/Issues';
import { IssueDetail } from './pages/IssueDetail';
import { CreateIssue } from './pages/CreateIssue';
import { EditIssue } from './pages/EditIssue';
import { Home } from './pages/Home';
import { Layout } from './components/layout/Layout';

function App() {
  return (
    <BrowserRouter>
      <Layout>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/users" element={<Users />} />
          <Route path="/users/new" element={<CreateUser />} />
          <Route path="/users/:id/edit" element={<EditUser />} />
          <Route path="/users/:id" element={<UserDetail />} />
          <Route path="/milestones" element={<Milestones />} />
          <Route path="/milestones/new" element={<CreateMilestone />} />
          <Route path="/milestones/:id/edit" element={<EditMilestone />} />
          <Route path="/milestones/:id" element={<MilestoneDetail />} />
          <Route path="/labels" element={<Labels />} />
          <Route path="/labels/new" element={<CreateLabel />} />
          <Route path="/labels/:id/edit" element={<EditLabel />} />
          <Route path="/labels/:id" element={<LabelDetail />} />
          <Route path="/issues" element={<Issues />} />
          <Route path="/issues/new" element={<CreateIssue />} />
          <Route path="/issues/:id/edit" element={<EditIssue />} />
          <Route path="/issues/:id" element={<IssueDetail />} />
        </Routes>
      </Layout>
    </BrowserRouter>
  );
}

export default App;
