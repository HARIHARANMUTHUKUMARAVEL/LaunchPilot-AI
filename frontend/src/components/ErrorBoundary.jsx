import { Component } from 'react';
import { AlertOctagon, RefreshCw } from 'lucide-react';
import './ErrorBoundary.css';

export default class ErrorBoundary extends Component {
  constructor(props) {
    super(props);
    this.state = { hasError: false };
  }

  static getDerivedStateFromError() {
    return { hasError: true };
  }

  componentDidCatch(error, info) {
    // In a production app this would report to an error-tracking service.
    console.error('LaunchPilot AI crashed:', error, info);
  }

  handleReload = () => {
    this.setState({ hasError: false });
    window.location.href = '/dashboard';
  };

  render() {
    if (this.state.hasError) {
      return (
        <div className="error-boundary">
          <div className="error-boundary-card">
            <div className="error-boundary-icon">
              <AlertOctagon size={28} />
            </div>
            <h1>Something went wrong</h1>
            <p>An unexpected error occurred. Your data is safe — try heading back to your dashboard.</p>
            <button className="btn btn-primary" onClick={this.handleReload}>
              <RefreshCw size={16} />
              Back to Dashboard
            </button>
          </div>
        </div>
      );
    }
    return this.props.children;
  }
}
