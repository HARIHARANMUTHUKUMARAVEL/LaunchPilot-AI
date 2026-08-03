import './LoadingSpinner.css';

export default function LoadingSpinner({ size = 'md', text, variant = 'dots' }) {
  return (
    <div className={`spinner-container ${size}`}>
      {variant === 'dots' ? (
        <div className="spinner-dots">
          <div className="spinner-dot" />
          <div className="spinner-dot" />
          <div className="spinner-dot" />
        </div>
      ) : (
        <div className="spinner-orbital" />
      )}
      {text && <span className="spinner-text">{text}</span>}
    </div>
  );
}
