import { CheckCircle2, Circle, Check } from 'lucide-react';
import './MilestoneCard.css';

export default function MilestoneCard({ milestone, onComplete, loading }) {
  const isCompleted = milestone.status === 'completed';
  const priorityClass = (milestone.priority || 'Medium').toLowerCase();

  return (
    <div className={`milestone-card ${isCompleted ? 'completed' : ''}`}>
      <div className="milestone-card-header">
        <div style={{ display: 'flex', alignItems: 'flex-start', gap: 'var(--space-sm)' }}>
          {isCompleted ? (
            <CheckCircle2 size={20} style={{ color: 'var(--success)', flexShrink: 0, marginTop: 2 }} />
          ) : (
            <Circle size={20} style={{ color: 'var(--text-muted)', flexShrink: 0, marginTop: 2 }} />
          )}
          <div>
            <div className="milestone-title">{milestone.title}</div>
            <div className="milestone-description">{milestone.description}</div>
          </div>
        </div>
      </div>

      <div className="milestone-footer">
        <div className="milestone-meta">
          <span className={`milestone-priority ${priorityClass}`}>
            {milestone.priority}
          </span>
          {milestone.order && (
            <span className="milestone-order">#{milestone.order}</span>
          )}
        </div>

        {!isCompleted && onComplete && (
          <button
            className="milestone-complete-btn"
            onClick={() => onComplete(milestone._id)}
            disabled={loading}
          >
            <Check size={14} />
            {loading ? 'Completing...' : 'Complete'}
          </button>
        )}

        {isCompleted && (
          <span className="milestone-status-badge completed">
            <CheckCircle2 size={14} />
            Completed
          </span>
        )}
      </div>
    </div>
  );
}
