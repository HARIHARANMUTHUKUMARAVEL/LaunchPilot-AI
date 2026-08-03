import { useState, useEffect, useRef } from 'react';
import { useParams } from 'react-router-dom';
import { milestoneAPI, roadmapAPI } from '../api/api';
import Navbar from '../components/Navbar';
import Sidebar from '../components/Sidebar';
import MilestoneCard from '../components/MilestoneCard';
import LoadingSpinner from '../components/LoadingSpinner';
import { MessageCircle, X, Send, Sparkles, CheckCircle2, ChevronRight, Zap } from 'lucide-react';
import { toastBus } from '../utils/toastBus';
import './Roadmap.css';

export default function Roadmap() {
  const { id } = useParams();
  const [milestones, setMilestones] = useState([]);
  const [loading, setLoading] = useState(true);
  const [completingId, setCompletingId] = useState(null);
  const [generatingNext, setGeneratingNext] = useState(false);

  // Chat drawer
  const [chatOpen, setChatOpen] = useState(false);
  const [messages, setMessages] = useState([]);
  const [chatInput, setChatInput] = useState('');
  const [chatLoading, setChatLoading] = useState(false);
  const messagesEndRef = useRef(null);

  const fetchMilestones = async () => {
    try {
      const data = await milestoneAPI.list(id);
      setMilestones(data);
    } catch (err) {
      console.error(err);
      toastBus.error('Could not load milestones. Please refresh and try again.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchMilestones();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [id]);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, chatLoading]);

  const handleComplete = async (milestoneId) => {
    setCompletingId(milestoneId);
    try {
      await milestoneAPI.complete(milestoneId);
      await fetchMilestones();
      toastBus.success('Milestone marked complete!');
    } catch (err) {
      console.error(err);
      toastBus.error('Could not complete that milestone. Please try again.');
    } finally {
      setCompletingId(null);
    }
  };

  const handleGenerateNext = async () => {
    setGeneratingNext(true);
    try {
      await roadmapAPI.generateNextLevel(id);
      await fetchMilestones();
      toastBus.success('Next roadmap level generated!');
    } catch (err) {
      console.error(err);
      toastBus.error('Could not generate the next level. Please try again.');
    } finally {
      setGeneratingNext(false);
    }
  };

  const handleChatSend = async (e) => {
    e.preventDefault();
    if (!chatInput.trim() || chatLoading) return;

    const userMsg = chatInput.trim();
    setChatInput('');
    setMessages(prev => [...prev, { role: 'user', content: userMsg }]);
    setChatLoading(true);

    try {
      const response = await roadmapAPI.chat(id, userMsg);
      setMessages(prev => [...prev, {
        role: 'assistant',
        content: response.reply,
        actions: response.actions || [],
      }]);
      // Refresh milestones if actions were taken
      if (response.actions && response.actions.length > 0) {
        await fetchMilestones();
      }
    } catch (err) {
      console.error('Roadmap chat request failed:', err);
      setMessages(prev => [...prev, {
        role: 'assistant',
        content: 'Sorry, something went wrong. Please try again.',
      }]);
    } finally {
      setChatLoading(false);
    }
  };

  // Group milestones by level
  const levelGroups = {};
  milestones.forEach(m => {
    const level = m.level || 1;
    if (!levelGroups[level]) levelGroups[level] = [];
    levelGroups[level].push(m);
  });
  const levels = Object.keys(levelGroups).sort((a, b) => a - b);

  // Check if current level is all completed
  const currentLevel = levels.length > 0 ? Math.max(...levels.map(Number)) : 1;
  const currentMilestones = levelGroups[currentLevel] || [];
  const allCurrentCompleted = currentMilestones.length > 0 &&
    currentMilestones.every(m => m.status === 'completed');

  const LEVEL_NAMES = {
    1: 'Foundation',
    2: 'Business Launch',
    3: 'First Customers',
    4: 'Growth',
    5: 'Scaling',
  };

  return (
    <div className="roadmap-page">
      <Navbar />
      <Sidebar reportId={id} />

      <div className="roadmap-content">
        <div className="roadmap-header">
          <h1>Business Roadmap</h1>
          <div className="roadmap-header-actions">
            <button className="btn btn-primary" onClick={() => setChatOpen(true)}>
              <MessageCircle size={16} />
              AI Mentor
            </button>
          </div>
        </div>

        {loading ? (
          <LoadingSpinner size="lg" text="Loading roadmap..." />
        ) : (
          <>
            {allCurrentCompleted && (
              <div className="roadmap-complete-banner">
                <span className="roadmap-complete-text">
                  <CheckCircle2 size={20} />
                  Level {currentLevel} Complete! Ready for the next stage.
                </span>
                <button
                  className="btn btn-success"
                  onClick={handleGenerateNext}
                  disabled={generatingNext}
                >
                  {generatingNext ? (
                    <>Generating...</>
                  ) : (
                    <>
                      <Zap size={16} />
                      Generate Level {currentLevel + 1}
                    </>
                  )}
                </button>
              </div>
            )}

            {levels.map((level, i) => {
              const levelMilestones = levelGroups[level];
              const completed = levelMilestones.filter(m => m.status === 'completed').length;
              const total = levelMilestones.length;

              return (
                <div key={level} className="roadmap-level-group" style={{ animationDelay: `${i * 0.1}s` }}>
                  <div className="roadmap-level-header">
                    <span className="roadmap-level-badge">{level}</span>
                    <span className="roadmap-level-title">
                      Level {level}: {LEVEL_NAMES[level] || 'Advanced'}
                    </span>
                    <span className="roadmap-level-progress">
                      {completed}/{total} completed
                    </span>
                  </div>
                  <div className="roadmap-milestones">
                    {levelMilestones.map((milestone) => (
                      <MilestoneCard
                        key={milestone._id}
                        milestone={milestone}
                        onComplete={handleComplete}
                        loading={completingId === milestone._id}
                      />
                    ))}
                  </div>
                </div>
              );
            })}

            {milestones.length === 0 && (
              <div style={{ textAlign: 'center', padding: 'var(--space-3xl)', color: 'var(--text-secondary)' }}>
                No milestones yet. Generate a business plan to get started.
              </div>
            )}
          </>
        )}
      </div>

      {/* Chat Toggle FAB */}
      {!chatOpen && (
        <div className="roadmap-chat-toggle">
          <button className="btn btn-primary" style={{ borderRadius: 'var(--radius-full)', width: 56, height: 56, padding: 0 }} onClick={() => setChatOpen(true)}>
            <Sparkles size={22} />
          </button>
        </div>
      )}

      {/* Chat Drawer */}
      {chatOpen && (
        <>
          <div className="chat-drawer-overlay" onClick={() => setChatOpen(false)} />
          <div className="chat-drawer">
            <div className="chat-drawer-header">
              <span className="chat-drawer-title">🤖 AI Roadmap Mentor</span>
              <button className="btn btn-ghost btn-icon" onClick={() => setChatOpen(false)}>
                <X size={18} />
              </button>
            </div>

            <div className="chat-drawer-messages">
              {messages.length === 0 && (
                <div style={{ textAlign: 'center', padding: 'var(--space-xl)', color: 'var(--text-tertiary)', fontSize: 'var(--font-sm)' }}>
                  Chat with your AI mentor to manage milestones, get advice, or update your roadmap.
                </div>
              )}
              {messages.map((msg, i) => (
                <div key={i} className={`chat-message ${msg.role}`}>
                  {msg.content}
                  {msg.actions && msg.actions.length > 0 && (
                    <div className="chat-actions-list">
                      {msg.actions.map((action, j) => (
                        <div key={j} className="chat-action-item">
                          <ChevronRight size={12} />
                          {action.type}: {action.title}
                        </div>
                      ))}
                    </div>
                  )}
                </div>
              ))}
              {chatLoading && (
                <div className="chat-typing">
                  <span className="chat-typing-dot" />
                  <span className="chat-typing-dot" />
                  <span className="chat-typing-dot" />
                </div>
              )}
              <div ref={messagesEndRef} />
            </div>

            <form className="chat-drawer-input" onSubmit={handleChatSend}>
              <input
                className="form-input"
                style={{ flex: 1 }}
                placeholder="Ask your AI mentor..."
                value={chatInput}
                onChange={(e) => setChatInput(e.target.value)}
                disabled={chatLoading}
              />
              <button className="btn btn-primary btn-icon" type="submit" disabled={chatLoading}>
                <Send size={16} />
              </button>
            </form>
          </div>
        </>
      )}
    </div>
  );
}
