import { useState, useRef, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { agentChatAPI } from '../api/api';
import Navbar from '../components/Navbar';
import Sidebar from '../components/Sidebar';
import { Send, Target, DollarSign, MapPinned, Scale, Coins, MessageCircle, Check, X } from 'lucide-react';
import './AgentChat.css';

const AGENTS = [
  { key: 'strategy', label: 'Strategy', icon: Target },
  { key: 'cost', label: 'Cost', icon: DollarSign },
  { key: 'location', label: 'Location', icon: MapPinned },
  { key: 'licenses', label: 'License', icon: Scale },
  { key: 'funding', label: 'Funding', icon: Coins },
];

export default function AgentChat() {
  const { id } = useParams();
  const [activeAgent, setActiveAgent] = useState('strategy');
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const messagesEndRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, loading]);

  const handleSend = async (e) => {
    e.preventDefault();
    if (!input.trim() || loading) return;

    const question = input.trim();
    setInput('');
    setMessages(prev => [...prev, { role: 'user', content: question }]);
    setLoading(true);

    try {
      const response = await agentChatAPI.ask(id, activeAgent, question);
      setMessages(prev => [...prev, {
        role: 'assistant',
        content: response.reply,
        suggestions: response.suggestions || [],
        agent: activeAgent,
      }]);
    } catch (err) {
      console.error('Agent chat request failed:', err);
      setMessages(prev => [...prev, {
        role: 'assistant',
        content: 'Sorry, something went wrong. Please try again.',
        agent: activeAgent,
      }]);
    } finally {
      setLoading(false);
    }
  };

  const handleSuggestion = async (suggestion, status) => {
    // The change was already saved by the backend, but for UX we show feedback
    setMessages(prev => prev.map(msg => ({
      ...msg,
      suggestions: msg.suggestions?.map(s =>
        s === suggestion ? { ...s, handled: status } : s
      ),
    })));
  };

  const currentAgentInfo = AGENTS.find(a => a.key === activeAgent);

  return (
    <div className="agent-chat-page">
      <Navbar />
      <Sidebar reportId={id} />

      <div className="agent-chat-content">
        <div className="agent-chat-header">
          <h1>Agent Chat</h1>
          <div className="agent-selector">
            {AGENTS.map(({ key, label, icon: Icon }) => (
              <button
                key={key}
                className={`agent-chip ${activeAgent === key ? 'active' : ''}`}
                onClick={() => setActiveAgent(key)}
              >
                <Icon size={14} />
                {label}
              </button>
            ))}
          </div>
        </div>

        <div className="agent-chat-area">
          <div className="agent-chat-messages">
            {messages.length === 0 && (
              <div className="agent-chat-welcome">
                <div className="agent-chat-welcome-icon">
                  <MessageCircle size={28} />
                </div>
                <h3>Chat with {currentAgentInfo?.label} Agent</h3>
                <p>Ask questions about your business {currentAgentInfo?.label.toLowerCase()} and get personalized AI advice.</p>
              </div>
            )}

            {messages.map((msg, i) => (
              <div key={i} className={`agent-msg ${msg.role}`}>
                {msg.role === 'assistant' && msg.agent && (
                  <div className="agent-msg-label">
                    {AGENTS.find(a => a.key === msg.agent)?.label || 'AI'} Agent
                  </div>
                )}
                <div className="agent-msg-bubble">{msg.content}</div>
                {msg.suggestions && msg.suggestions.length > 0 && (
                  <div className="agent-suggestions">
                    {msg.suggestions.map((s, j) => (
                      <div key={j} className="agent-suggestion-card">
                        <div className="agent-suggestion-header">
                          💡 AI Suggestion: {s.field}
                        </div>
                        <div className="agent-suggestion-detail">
                          {s.current_value} → <strong>{s.suggested_value}</strong>
                          <br />
                          <span style={{ color: 'var(--text-tertiary)' }}>{s.reason}</span>
                        </div>
                        {!s.handled && (
                          <div className="agent-suggestion-actions">
                            <button className="btn btn-success btn-sm" onClick={() => handleSuggestion(s, 'accepted')}>
                              <Check size={12} /> Accept
                            </button>
                            <button className="btn btn-danger btn-sm" onClick={() => handleSuggestion(s, 'rejected')}>
                              <X size={12} /> Reject
                            </button>
                          </div>
                        )}
                        {s.handled && (
                          <div style={{ fontSize: 'var(--font-xs)', color: s.handled === 'accepted' ? 'var(--success-light)' : 'var(--text-muted)', fontWeight: 600 }}>
                            {s.handled === 'accepted' ? '✓ Accepted' : '✕ Rejected'}
                          </div>
                        )}
                      </div>
                    ))}
                  </div>
                )}
              </div>
            ))}

            {loading && (
              <div className="chat-typing" style={{ alignSelf: 'flex-start' }}>
                <span className="chat-typing-dot" />
                <span className="chat-typing-dot" />
                <span className="chat-typing-dot" />
              </div>
            )}

            <div ref={messagesEndRef} />
          </div>

          <form className="agent-chat-input" onSubmit={handleSend}>
            <input
              className="form-input"
              placeholder={`Ask the ${currentAgentInfo?.label} agent...`}
              value={input}
              onChange={(e) => setInput(e.target.value)}
              disabled={loading}
            />
            <button className="btn btn-primary btn-icon" type="submit" disabled={loading}>
              <Send size={16} />
            </button>
          </form>
        </div>
      </div>
    </div>
  );
}
