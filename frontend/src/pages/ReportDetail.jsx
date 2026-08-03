import { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { reportAPI } from '../api/api';
import Navbar from '../components/Navbar';
import Sidebar from '../components/Sidebar';
import LoadingSpinner from '../components/LoadingSpinner';
import { MapPin, IndianRupee, Calendar, Download, Target, DollarSign, MapPinned, Scale, Coins, Route, TrendingUp } from 'lucide-react';
import ErrorState from '../components/ErrorState';
import { toastBus } from '../utils/toastBus';
import './ReportDetail.css';

const TABS = [
  { key: 'strategy', label: 'Strategy', icon: Target },
  { key: 'cost', label: 'Cost', icon: DollarSign },
  { key: 'location_analysis', label: 'Location', icon: MapPinned },
  { key: 'licenses', label: 'Licenses', icon: Scale },
  { key: 'funding', label: 'Funding', icon: Coins },
  { key: 'roadmap', label: 'Roadmap', icon: Route },
  { key: 'progress', label: 'Progress', icon: TrendingUp },
];

export default function ReportDetail() {
  const { id } = useParams();
  const [report, setReport] = useState(null);
  const [loading, setLoading] = useState(true);
  const [activeTab, setActiveTab] = useState('strategy');
  const [downloadingPdf, setDownloadingPdf] = useState(false);
  const [error, setError] = useState(false);

  const loadReport = () => {
    setLoading(true);
    setError(false);
    reportAPI.get(id)
      .then(setReport)
      .catch((err) => {
        console.error(err);
        setError(true);
      })
      .finally(() => setLoading(false));
  };

  useEffect(() => {
    loadReport();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [id]);

  const handleDownloadPDF = async () => {
    setDownloadingPdf(true);
    try {
      const blob = await reportAPI.downloadPDF(id);
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = 'LaunchPilot_Report.pdf';
      document.body.appendChild(a);
      a.click();
      a.remove();
      window.URL.revokeObjectURL(url);
      toastBus.success('Report downloaded successfully.');
    } catch (err) {
      console.error('PDF download failed:', err);
      toastBus.error('Could not download the PDF. Please try again.');
    } finally {
      setDownloadingPdf(false);
    }
  };

  const formatBudget = (budget) => {
    if (!budget) return 'N/A';
    const num = Number(budget);
    if (num >= 10000000) return `₹${(num / 10000000).toFixed(1)} Cr`;
    if (num >= 100000) return `₹${(num / 100000).toFixed(1)} L`;
    return `₹${num.toLocaleString('en-IN')}`;
  };

  const formatDate = (dateStr) => {
    if (!dateStr) return '';
    return new Date(dateStr).toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' });
  };

  if (loading) {
    return (
      <div className="report-detail">
        <Navbar />
        <Sidebar reportId={id} />
        <div className="report-content">
          <LoadingSpinner size="lg" text="Loading report..." />
        </div>
      </div>
    );
  }

  if (!report) {
    return (
      <div className="report-detail">
        <Navbar />
        <Sidebar reportId={id} />
        <div className="report-content">
          <ErrorState
            title={error ? "Couldn't load this report" : 'Report not found'}
            message={
              error
                ? 'Something went wrong while fetching this report.'
                : "This report doesn't exist or may have been removed."
            }
            onRetry={error ? loadReport : undefined}
          />
        </div>
      </div>
    );
  }

  const activeTabInfo = TABS.find(t => t.key === activeTab);

  return (
    <div className="report-detail">
      <Navbar />
      <Sidebar reportId={id} businessName={report.business_name} />

      <div className="report-content">
        <div className="report-header">
          <div className="report-header-info">
            <h1>{report.business_name}</h1>
            <div className="report-header-meta">
              <span className="report-header-meta-item">
                <MapPin size={14} /> {report.location}
              </span>
              <span className="report-header-meta-item">
                <IndianRupee size={14} /> {formatBudget(report.budget)}
              </span>
              <span className="report-header-meta-item">
                <Calendar size={14} /> {formatDate(report.created_at)}
              </span>
            </div>
          </div>
          <button
            id="download-pdf"
            className="btn btn-secondary"
            onClick={handleDownloadPDF}
            disabled={downloadingPdf}
          >
            <Download size={16} />
            {downloadingPdf ? 'Downloading...' : 'Download PDF'}
          </button>
        </div>

        {/* Stats */}
        <div className="report-stats-grid">
          <div className="report-stat-card" style={{ animationDelay: '0s' }}>
            <div className="report-stat-label">Business Name</div>
            <div className="report-stat-value">{report.business_name}</div>
          </div>
          <div className="report-stat-card" style={{ animationDelay: '0.1s' }}>
            <div className="report-stat-label">Location</div>
            <div className="report-stat-value">{report.location}</div>
          </div>
          <div className="report-stat-card" style={{ animationDelay: '0.2s' }}>
            <div className="report-stat-label">Budget</div>
            <div className="report-stat-value">{formatBudget(report.budget)}</div>
          </div>
        </div>

        {/* Tabs */}
        <div className="report-tabs">
          {TABS.map((tab) => (
            <button
              key={tab.key}
              className={`report-tab ${activeTab === tab.key ? 'active' : ''}`}
              onClick={() => setActiveTab(tab.key)}
            >
              {tab.label}
            </button>
          ))}
        </div>

        {/* Content */}
        <div className="report-section">
          <div className="report-section-title">
            {activeTabInfo && <activeTabInfo.icon size={20} style={{ color: 'var(--accent-blue)' }} />}
            {activeTabInfo?.label} Report
          </div>
          <div className="report-section-content">
            {report[activeTab] || 'No data available for this section.'}
          </div>
        </div>
      </div>
    </div>
  );
}
