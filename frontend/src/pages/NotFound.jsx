import { Link } from 'react-router-dom';
import { Compass, ArrowLeft } from 'lucide-react';
import Navbar from '../components/Navbar';
import { useAuth } from '../context/AuthContext';
import './NotFound.css';

export default function NotFound() {
  const { user } = useAuth();

  return (
    <div className="not-found-page">
      <Navbar />
      <div className="not-found-bg" />
      <div className="not-found-content animate-fade-in-up">
        <div className="not-found-icon">
          <Compass size={32} />
        </div>
        <div className="not-found-code">404</div>
        <h1>Lost in orbit</h1>
        <p>The page you're looking for doesn't exist or may have moved.</p>
        <Link to={user ? '/dashboard' : '/'} className="btn btn-primary btn-lg">
          <ArrowLeft size={18} />
          {user ? 'Back to Dashboard' : 'Back to Home'}
        </Link>
      </div>
    </div>
  );
}
