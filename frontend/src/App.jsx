import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { AuthProvider } from './context/AuthContext';
import ProtectedRoute from './components/ProtectedRoute';
import ErrorBoundary from './components/ErrorBoundary';
import ToastContainer from './components/ToastContainer';

import Landing from './pages/Landing';
import Login from './pages/Login';
import Register from './pages/Register';
import Dashboard from './pages/Dashboard';
import NewBusiness from './pages/NewBusiness';
import ReportDetail from './pages/ReportDetail';
import Roadmap from './pages/Roadmap';
import AgentChat from './pages/AgentChat';
import BusinessHealth from './pages/BusinessHealth';
import NotFound from './pages/NotFound';

export default function App() {
  return (
    <ErrorBoundary>
      <BrowserRouter>
        <AuthProvider>
          <ToastContainer />
          <Routes>
            {/* Public Routes */}
            <Route path="/" element={<Landing />} />
            <Route path="/login" element={<Login />} />
            <Route path="/register" element={<Register />} />

            {/* Protected Routes */}
            <Route path="/dashboard" element={<ProtectedRoute><Dashboard /></ProtectedRoute>} />
            <Route path="/new-business" element={<ProtectedRoute><NewBusiness /></ProtectedRoute>} />
            <Route path="/report/:id" element={<ProtectedRoute><ReportDetail /></ProtectedRoute>} />
            <Route path="/report/:id/roadmap" element={<ProtectedRoute><Roadmap /></ProtectedRoute>} />
            <Route path="/report/:id/chat" element={<ProtectedRoute><AgentChat /></ProtectedRoute>} />
            <Route path="/report/:id/health" element={<ProtectedRoute><BusinessHealth /></ProtectedRoute>} />

            {/* Fallback */}
            <Route path="*" element={<NotFound />} />
          </Routes>
        </AuthProvider>
      </BrowserRouter>
    </ErrorBoundary>
  );
}
