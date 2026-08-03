import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { reportAPI } from '../api/api';
import Navbar from '../components/Navbar';
import LoadingSpinner from '../components/LoadingSpinner';
import { PlusCircle, Briefcase, MapPin, IndianRupee, ArrowRight, Rocket } from 'lucide-react';
import ErrorState from '../components/ErrorState';
import './Dashboard.css';

export default function Dashboard() {
  const { user } = useAuth();
  const [reports, setReports] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(false);

  const loadReports = () => {
    setLoading(true);
    setError(false);
    reportAPI.list()
      .then(setReports)
      .catch((err) => {
        console.error(err);
        setError(true);
      })
      .finally(() => setLoading(false));
  };

  useEffect(() => {
    loadReports();
  }, []);

  const formatDate = (dateStr) => {
    if (!dateStr) return '';
    const date = new Date(dateStr);
    return date.toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' });
  };

  const formatBudget = (budget) => {
    if (!budget) return 'N/A';
    const num = Number(budget);
    if (num >= 10000000) return `₹${(num / 10000000).toFixed(1)} Cr`;
    if (num >= 100000) return `₹${(num / 100000).toFixed(1)} L`;
    if (num >= 1000) return `₹${(num / 1000).toFixed(0)}K`;
    return `₹${num}`;
  };

  return (
    <div className="dashboard">
      <Navbar />
      <div className="dashboard-inner">
        <div className="dashboard-welcome">
          <h1 className="dashboard-welcome-title">
            Welcome back, {user?.name?.split(' ')[0]} 👋
          </h1>
          <p className="dashboard-welcome-sub">
            Manage your businesses and track their growth journey
          </p>
        </div>

        <div className="dashboard-actions">
          <span className="dashboard-count">
            {reports.length} {reports.length === 1 ? 'Business' : 'Businesses'}
          </span>
          <Link to="/new-business" className="btn btn-primary">
            <PlusCircle size={16} />
            New Business
          </Link>
        </div>

        {loading ? (
          <LoadingSpinner size="lg" text="Loading your businesses..." />
        ) : error ? (
          <ErrorState
            title="Couldn't load your businesses"
            message="Something went wrong while fetching your dashboard data."
            onRetry={loadReports}
          />
        ) : reports.length === 0 ? (
          <div className="dashboard-empty">
            <div className="dashboard-empty-icon">
              <Rocket size={36} />
            </div>
            <h3 className="dashboard-empty-title">No businesses yet</h3>
            <p className="dashboard-empty-desc">
              Create your first business plan and let AI guide your entrepreneurial journey.
            </p>
            <Link to="/new-business" className="btn btn-primary btn-lg">
              <PlusCircle size={18} />
              Create Your First Business
            </Link>
          </div>
        ) : (
          <div className="dashboard-grid">
            {reports.map((report, i) => (
              <Link
                key={report._id}
                to={`/report/${report._id}`}
                className="report-card"
                style={{ animationDelay: `${i * 0.08}s` }}
              >
                <div className="report-card-header">
                  <div className="report-card-icon">
                    <Briefcase size={20} />
                  </div>
                  <span className="report-card-date">{formatDate(report.created_at)}</span>
                </div>
                <h3 className="report-card-name">{report.business_name}</h3>
                <div className="report-card-details">
                  <div className="report-card-detail">
                    <MapPin size={14} className="report-card-detail-icon" />
                    {report.location}
                  </div>
                  <div className="report-card-detail">
                    <IndianRupee size={14} className="report-card-detail-icon" />
                    {formatBudget(report.budget)}
                  </div>
                </div>
                <div className="report-card-arrow">
                  View Report <ArrowRight size={14} />
                </div>
              </Link>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
