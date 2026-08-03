import { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { healthAPI } from '../api/api';
import Navbar from '../components/Navbar';
import Sidebar from '../components/Sidebar';
import HealthGauge from '../components/HealthGauge';
import LoadingSpinner from '../components/LoadingSpinner';
import { CheckCircle2, AlertTriangle, Lightbulb, Target, BarChart3, ShieldCheck, AlertCircle } from 'lucide-react';
import ErrorState from '../components/ErrorState';
import './BusinessHealth.css';

const CATEGORY_COLORS = {
  report: '#3b82f6',
  roadmap: '#8b5cf6',
  milestones: '#10b981',
  memory: '#f59e0b',
};

const CATEGORY_MAX = {
  report: 20,
  roadmap: 20,
  milestones: 30,
  memory: 15,
};

export default function BusinessHealth() {
  const { id } = useParams();
  const [health, setHealth] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(false);

  const loadHealth = () => {
    setLoading(true);
    setError(false);
    healthAPI.get(id)
      .then(setHealth)
      .catch((err) => {
        console.error(err);
        setError(true);
      })
      .finally(() => setLoading(false));
  };

  useEffect(() => {
    loadHealth();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [id]);

  if (loading) {
    return (
      <div className="health-page">
        <Navbar />
        <Sidebar reportId={id} />
        <div className="health-content">
          <LoadingSpinner size="lg" text="Analyzing business health..." />
        </div>
      </div>
    );
  }

  if (!health) {
    return (
      <div className="health-page">
        <Navbar />
        <Sidebar reportId={id} />
        <div className="health-content">
          <ErrorState
            title="Unable to load health data"
            message="Something went wrong while analyzing this business."
            onRetry={error ? loadHealth : undefined}
          />
        </div>
      </div>
    );
  }

  return (
    <div className="health-page">
      <Navbar />
      <Sidebar reportId={id} />

      <div className="health-content">
        <div className="health-header">
          <h1>Business Health</h1>
        </div>

        <div className="health-grid">
          {/* Score Panel */}
          <div className="health-score-panel">
            <HealthGauge score={health.overall_score} status={health.status} />

            {/* Category Breakdown */}
            <div style={{ marginTop: 'var(--space-xl)', textAlign: 'left' }}>
              <div style={{ fontSize: 'var(--font-sm)', fontWeight: 600, marginBottom: 'var(--space-md)', color: 'var(--text-secondary)' }}>
                Score Breakdown
              </div>
              <div className="health-categories">
                {health.categories && Object.entries(health.categories).map(([key, value]) => (
                  <div key={key} className="health-category">
                    <span className="health-category-label">{key}</span>
                    <div className="health-category-bar">
                      <div
                        className="health-category-bar-fill"
                        style={{
                          width: `${(value / (CATEGORY_MAX[key] || 30)) * 100}%`,
                          background: CATEGORY_COLORS[key] || 'var(--accent-blue)',
                        }}
                      />
                    </div>
                    <span className="health-category-value">{value}</span>
                  </div>
                ))}
              </div>
            </div>
          </div>

          {/* Details Panel */}
          <div className="health-details">
            {/* Progress */}
            <div className="health-progress-card" style={{ animationDelay: '0.1s' }}>
              <div className="health-progress-card-title">
                <BarChart3 size={18} style={{ color: 'var(--accent-blue)' }} />
                Milestone Progress
              </div>
              <div className="health-progress-bar-container">
                <div
                  className="health-progress-bar-fill"
                  style={{ width: `${health.progress?.completion_percentage || 0}%` }}
                />
              </div>
              <div className="health-progress-stats">
                <span>{health.progress?.completed || 0} completed</span>
                <span>{health.progress?.pending || 0} pending</span>
                <span>{health.progress?.completion_percentage || 0}%</span>
              </div>
            </div>

            {/* Strengths */}
            {health.strengths && health.strengths.length > 0 && (
              <div className="health-progress-card" style={{ animationDelay: '0.2s' }}>
                <div className="health-progress-card-title">
                  <ShieldCheck size={18} style={{ color: 'var(--success)' }} />
                  Strengths
                </div>
                <div className="health-list">
                  {health.strengths.map((s, i) => (
                    <div key={i} className="health-list-item strength">
                      <CheckCircle2 size={14} style={{ flexShrink: 0, marginTop: 2 }} />
                      {typeof s === 'string' ? s : s.message || JSON.stringify(s)}
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Risks */}
            {health.risks && health.risks.length > 0 && (
              <div className="health-progress-card" style={{ animationDelay: '0.3s' }}>
                <div className="health-progress-card-title">
                  <AlertCircle size={18} style={{ color: 'var(--error)' }} />
                  Risks
                </div>
                <div className="health-list">
                  {health.risks.map((r, i) => {
                    const severity = typeof r === 'object' ? (r.severity || 'High') : 'Medium';
                    const message = typeof r === 'string' ? r : r.message || JSON.stringify(r);
                    return (
                      <div key={i} className={`health-list-item risk ${severity.toLowerCase()}`}>
                        <AlertTriangle size={14} style={{ flexShrink: 0, marginTop: 2 }} />
                        <span>{message}</span>
                        <span className={`badge badge-${severity === 'High' ? 'red' : severity === 'Medium' ? 'amber' : 'blue'}`} style={{ marginLeft: 'auto', flexShrink: 0 }}>
                          {severity}
                        </span>
                      </div>
                    );
                  })}
                </div>
              </div>
            )}

            {/* AI Recommendations */}
            {health.recommendations && health.recommendations.length > 0 && (
              <div className="health-progress-card" style={{ animationDelay: '0.4s' }}>
                <div className="health-progress-card-title">
                  <Lightbulb size={18} style={{ color: 'var(--warning)' }} />
                  AI Recommendations
                </div>
                <div className="health-list">
                  {health.recommendations.map((rec, i) => (
                    <div key={i} className="health-list-item recommendation">
                      <Lightbulb size={14} style={{ flexShrink: 0, marginTop: 2, color: 'var(--warning)' }} />
                      {rec}
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* AI Summary */}
            {health.summary && (
              <div className="health-progress-card" style={{ animationDelay: '0.45s' }}>
                <div className="health-progress-card-title">
                  <Target size={18} style={{ color: 'var(--accent-purple)' }} />
                  AI Summary
                </div>
                <div style={{ fontSize: 'var(--font-sm)', color: 'var(--text-secondary)', lineHeight: 1.7, whiteSpace: 'pre-wrap' }}>
                  {health.summary}
                </div>
              </div>
            )}

            {/* Next Priorities */}
            {health.next_priority && health.next_priority.length > 0 && (
              <div className="health-progress-card" style={{ animationDelay: '0.5s' }}>
                <div className="health-progress-card-title">
                  <Target size={18} style={{ color: 'var(--accent-blue)' }} />
                  Next Priorities
                </div>
                <div className="health-priority-list">
                  {health.next_priority.map((p, i) => (
                    <div key={i} className="health-priority-item">
                      <span className="health-priority-number">{i + 1}</span>
                      {p}
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
