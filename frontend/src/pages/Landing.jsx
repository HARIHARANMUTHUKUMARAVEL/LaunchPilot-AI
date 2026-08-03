import { Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { Rocket, Brain, Map, Activity, MessageCircle, FileText, ArrowRight, Sparkles } from 'lucide-react';
import Navbar from '../components/Navbar';
import './Landing.css';

const features = [
  {
    icon: Brain,
    color: 'blue',
    title: '7 AI Agents',
    desc: 'Strategy, Cost, Location, License, Funding, Roadmap & Progress agents analyze your business from every angle.',
  },
  {
    icon: Map,
    color: 'purple',
    title: 'Smart Roadmap',
    desc: 'AI-generated growth roadmap with milestones that evolve as you complete each business stage.',
  },
  {
    icon: Activity,
    color: 'green',
    title: 'Health Score',
    desc: 'Real-time business health scoring with strengths, risks, and AI-powered recommendations.',
  },
  {
    icon: MessageCircle,
    color: 'cyan',
    title: 'AI Chat Mentor',
    desc: 'Chat with specialized AI agents for personalized advice on any aspect of your business.',
  },
  {
    icon: FileText,
    color: 'amber',
    title: 'PDF Reports',
    desc: 'Download comprehensive business reports covering strategy, costs, funding, and more.',
  },
  {
    icon: Sparkles,
    color: 'rose',
    title: 'Business Memory',
    desc: 'AI remembers your preferences, goals, and progress to give increasingly personalized guidance.',
  },
];

export default function Landing() {
  const { user } = useAuth();

  return (
    <div className="landing">
      <Navbar />

      {/* Hero */}
      <section className="landing-hero">
        <div className="landing-hero-bg">
          <div className="landing-orb landing-orb-1" />
          <div className="landing-orb landing-orb-2" />
        </div>
        <div className="landing-hero-content">
          <div className="landing-badge">
            <span className="landing-badge-dot" />
            AI-Powered Business Intelligence
          </div>
          <h1 className="landing-title">
            Launch Your Business
            <br />
            with <span className="landing-title-gradient">AI Confidence</span>
          </h1>
          <p className="landing-subtitle">
            LaunchPilot AI orchestrates 7 specialized agents to generate business strategies,
            cost estimates, growth roadmaps, and real-time health scores — all tailored to your vision.
          </p>
          <div className="landing-ctas">
            {user ? (
              <Link to="/dashboard" className="btn btn-primary btn-lg">
                Go to Dashboard
                <ArrowRight size={18} />
              </Link>
            ) : (
              <>
                <Link to="/register" className="btn btn-primary btn-lg">
                  Get Started Free
                  <ArrowRight size={18} />
                </Link>
                <Link to="/login" className="btn btn-secondary btn-lg">
                  Sign In
                </Link>
              </>
            )}
          </div>
        </div>
      </section>

      {/* Features */}
      <section className="landing-features">
        <div className="landing-features-inner">
          <div className="landing-features-header">
            <h2 className="landing-features-title">Everything You Need to Launch</h2>
            <p className="landing-features-subtitle">
              Powered by multi-agent AI to cover every dimension of your business journey
            </p>
          </div>
          <div className="landing-features-grid">
            {features.map((f, i) => (
              <div
                key={f.title}
                className="landing-feature-card"
                style={{ animationDelay: `${i * 0.1}s` }}
              >
                <div className={`landing-feature-icon ${f.color}`}>
                  <f.icon size={22} />
                </div>
                <h3 className="landing-feature-title">{f.title}</h3>
                <p className="landing-feature-desc">{f.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA */}
      <section className="landing-cta-section">
        <div className="landing-cta-card">
          <h2 className="landing-cta-title">Ready to Launch Your Dream Business?</h2>
          <p className="landing-cta-subtitle">
            Join entrepreneurs using AI to plan, launch, and grow their businesses.
          </p>
          <Link to={user ? '/dashboard' : '/register'} className="btn btn-primary btn-lg" style={{ position: 'relative' }}>
            <Rocket size={18} />
            {user ? 'Go to Dashboard' : 'Start Building Now'}
          </Link>
        </div>
      </section>

      {/* Footer */}
      <footer className="landing-footer">
        © {new Date().getFullYear()} LaunchPilot AI. Built with intelligence.
      </footer>
    </div>
  );
}
