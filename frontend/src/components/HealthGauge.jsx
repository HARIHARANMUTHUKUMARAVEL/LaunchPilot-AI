import { useEffect, useState } from 'react';
import './HealthGauge.css';

const STATUS_COLORS = {
  Excellent: '#10b981',
  Good: '#3b82f6',
  Average: '#f59e0b',
  Poor: '#ef4444',
};

export default function HealthGauge({ score = 0, status = 'Poor' }) {
  const [animatedScore, setAnimatedScore] = useState(0);

  useEffect(() => {
    let start = 0;
    const duration = 1200;
    const step = (timestamp) => {
      if (!start) start = timestamp;
      const progress = Math.min((timestamp - start) / duration, 1);
      const eased = 1 - Math.pow(1 - progress, 3);
      setAnimatedScore(Math.round(eased * score));
      if (progress < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }, [score]);

  const radius = 75;
  const circumference = 2 * Math.PI * radius;
  const offset = circumference - (animatedScore / 100) * circumference;
  const color = STATUS_COLORS[status] || '#3b82f6';

  return (
    <div className="health-gauge">
      <div className="health-gauge-svg">
        <svg width="180" height="180" viewBox="0 0 180 180">
          <circle className="health-gauge-bg" cx="90" cy="90" r={radius} />
          <circle
            className="health-gauge-fill"
            cx="90"
            cy="90"
            r={radius}
            stroke={color}
            strokeDasharray={circumference}
            strokeDashoffset={offset}
          />
        </svg>
        <div className="health-gauge-center">
          <div className="health-gauge-score" style={{ color }}>{animatedScore}</div>
          <div className="health-gauge-label">out of 100</div>
        </div>
      </div>
      <div className="health-gauge-status" style={{ color }}>{status}</div>
    </div>
  );
}
