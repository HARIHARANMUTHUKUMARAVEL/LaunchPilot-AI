import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { reportAPI } from '../api/api';
import Navbar from '../components/Navbar';
import LoadingSpinner from '../components/LoadingSpinner';
import { Briefcase, MapPin, IndianRupee, Rocket, ArrowRight } from 'lucide-react';
import './NewBusiness.css';

const AGENT_STEPS = [
  'Analyzing Strategy...',
  'Estimating Costs...',
  'Evaluating Location...',
  'Checking Licenses...',
  'Finding Funding...',
  'Building Roadmap...',
  'Evaluating Progress...',
];

export default function NewBusiness() {
  const navigate = useNavigate();
  const [businessName, setBusinessName] = useState('');
  const [location, setLocation] = useState('');
  const [budget, setBudget] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const [currentStep, setCurrentStep] = useState(0);

  useEffect(() => {
    if (!loading) return;
    const interval = setInterval(() => {
      setCurrentStep((prev) => {
        if (prev < AGENT_STEPS.length - 1) return prev + 1;
        return prev;
      });
    }, 3000);
    return () => clearInterval(interval);
  }, [loading]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    if (!businessName || !location || !budget) {
      setError('Please fill in all fields');
      return;
    }
    setLoading(true);
    setCurrentStep(0);
    try {
      const result = await reportAPI.create(businessName, location, Number(budget));
      const reportId = result?.report?.report_id;
      if (reportId) {
        navigate(`/report/${reportId}`);
      } else {
        navigate('/dashboard');
      }
    } catch (err) {
      setError(err.message || 'Failed to generate business plan');
      setLoading(false);
    }
  };

  return (
    <div className="new-business">
      <Navbar />

      {loading && (
        <div className="new-business-loading">
          <LoadingSpinner size="lg" variant="orbital" />
          <div className="new-business-loading-text">Generating Your Business Plan</div>
          <div className="new-business-loading-sub">Our AI agents are working on it...</div>
          <div className="generating-steps">
            {AGENT_STEPS.map((step, i) => (
              <div
                key={step}
                className={`generating-step ${i === currentStep ? 'active' : ''} ${i < currentStep ? 'done' : ''}`}
              >
                <span className="generating-step-dot" />
                {step}
              </div>
            ))}
          </div>
        </div>
      )}

      <div className="new-business-card">
        <div className="new-business-header">
          <div className="new-business-icon">
            <Rocket size={26} />
          </div>
          <h1 className="new-business-title">New Business</h1>
          <p className="new-business-subtitle">
            Tell us about your business idea and our AI agents will create a comprehensive plan
          </p>
        </div>

        {error && <div className="auth-error" style={{ marginBottom: 'var(--space-md)' }}>{error}</div>}

        <form className="new-business-form" onSubmit={handleSubmit}>
          <div className="form-group">
            <label className="form-label">Business Name</label>
            <div style={{ position: 'relative' }}>
              <Briefcase size={16} className="new-business-field-icon" />
              <input
                id="business-name"
                type="text"
                className="form-input"
                style={{ paddingLeft: 40 }}
                placeholder="e.g., Freshly Baked Cafe"
                value={businessName}
                onChange={(e) => setBusinessName(e.target.value)}
              />
            </div>
          </div>

          <div className="form-group">
            <label className="form-label">Location</label>
            <div style={{ position: 'relative' }}>
              <MapPin size={16} className="new-business-field-icon" />
              <input
                id="business-location"
                type="text"
                className="form-input"
                style={{ paddingLeft: 40 }}
                placeholder="e.g., Chennai, Tamil Nadu"
                value={location}
                onChange={(e) => setLocation(e.target.value)}
              />
            </div>
          </div>

          <div className="form-group">
            <label className="form-label">Budget (₹)</label>
            <div style={{ position: 'relative' }}>
              <IndianRupee size={16} className="new-business-field-icon" />
              <input
                id="business-budget"
                type="number"
                className="form-input"
                style={{ paddingLeft: 40 }}
                placeholder="e.g., 500000"
                value={budget}
                onChange={(e) => setBudget(e.target.value)}
              />
            </div>
          </div>

          <button
            id="generate-plan"
            type="submit"
            className="btn btn-primary btn-lg"
            disabled={loading}
            style={{ width: '100%' }}
          >
            Generate Business Plan
            <ArrowRight size={18} />
          </button>
        </form>
      </div>
    </div>
  );
}
