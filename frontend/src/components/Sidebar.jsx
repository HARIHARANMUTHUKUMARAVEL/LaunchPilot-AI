import { NavLink, Link } from 'react-router-dom';
import { FileText, Map, MessageCircle, Activity, ArrowLeft } from 'lucide-react';
import './Sidebar.css';

export default function Sidebar({ reportId, businessName }) {
  const links = [
    { to: `/report/${reportId}`, icon: FileText, label: 'Report', end: true },
    { to: `/report/${reportId}/roadmap`, icon: Map, label: 'Roadmap' },
    { to: `/report/${reportId}/chat`, icon: MessageCircle, label: 'Agent Chat' },
    { to: `/report/${reportId}/health`, icon: Activity, label: 'Business Health' },
  ];

  return (
    <aside className="sidebar">
      <Link to="/dashboard" className="sidebar-back">
        <ArrowLeft size={16} />
        All Businesses
      </Link>

      {businessName && (
        <div className="sidebar-business-name">
          <div className="sidebar-business-label">Business</div>
          <div className="sidebar-business-value">{businessName}</div>
        </div>
      )}

      <div className="sidebar-content">
        <div className="sidebar-section">
          <div className="sidebar-section-title">Navigation</div>
          {links.map(({ to, icon: Icon, label, end }) => (
            <NavLink
              key={to}
              to={to}
              end={end}
              className={({ isActive }) => `sidebar-link ${isActive ? 'active' : ''}`}
            >
              <span className="sidebar-icon"><Icon size={18} /></span>
              {label}
            </NavLink>
          ))}
        </div>
      </div>
    </aside>
  );
}
