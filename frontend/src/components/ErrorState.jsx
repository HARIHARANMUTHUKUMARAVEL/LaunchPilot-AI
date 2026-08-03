import { AlertCircle, RefreshCw } from 'lucide-react';
import './ErrorState.css';

export default function ErrorState({
  title = 'Something went wrong',
  message = "We couldn't load this data. Please try again.",
  onRetry,
}) {
  return (
    <div className="error-state animate-fade-in">
      <div className="error-state-icon">
        <AlertCircle size={26} />
      </div>
      <h3 className="error-state-title">{title}</h3>
      <p className="error-state-message">{message}</p>
      {onRetry && (
        <button className="btn btn-secondary btn-sm" onClick={onRetry}>
          <RefreshCw size={14} />
          Try Again
        </button>
      )}
    </div>
  );
}
