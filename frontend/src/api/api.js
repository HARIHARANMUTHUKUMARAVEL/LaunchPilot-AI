import { toastBus } from '../utils/toastBus';

// Falls back to localhost for local dev; set VITE_API_BASE in .env for other environments.
const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000';

function getToken() {
  return localStorage.getItem('launchpilot_token');
}

async function request(endpoint, options = {}) {
  const token = getToken();
  const headers = {
    'Content-Type': 'application/json',
    ...(token && { Authorization: `Bearer ${token}` }),
    ...options.headers,
  };

  let response;
  try {
    response = await fetch(`${API_BASE}${endpoint}`, {
      ...options,
      headers,
    });
  } catch {
    toastBus.error('Unable to reach the server. Check your connection and try again.');
    throw new Error('Network error');
  }

  if (response.status === 401) {
    const hadSession = !!token;
    localStorage.removeItem('launchpilot_token');
    localStorage.removeItem('launchpilot_user');
    if (hadSession && !endpoint.includes('/auth/login')) {
      toastBus.warning('Your session has expired. Please sign in again.');
    }
    if (window.location.pathname !== '/login') {
      window.location.href = '/login';
    }
    throw new Error('Unauthorized');
  }

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Something went wrong' }));
    throw new Error(error.detail || 'Request failed');
  }

  // Handle PDF download
  const contentType = response.headers.get('content-type');
  if (contentType && contentType.includes('application/pdf')) {
    return response.blob();
  }

  return response.json();
}

// ── Auth ──
export const authAPI = {
  login: (email, password) =>
    request('/auth/login', {
      method: 'POST',
      body: JSON.stringify({ email, password }),
    }),

  register: (name, email, password) =>
    request('/auth/register', {
      method: 'POST',
      body: JSON.stringify({ name, email, password }),
    }),

  me: () => request('/auth/me'),
};

// ── Reports ──
export const reportAPI = {
  list: () => request('/reports'),

  get: (reportId) => request(`/report/${reportId}`),

  create: (businessName, location, budget) =>
    request('/business-plan', {
      method: 'POST',
      body: JSON.stringify({
        business_name: businessName,
        location,
        budget: Number(budget),
      }),
    }),

  downloadPDF: (reportId) => request(`/report/${reportId}/pdf`),
};

// ── Milestones ──
export const milestoneAPI = {
  list: (reportId) => request(`/milestones/${reportId}`),

  complete: (milestoneId) =>
    request('/complete-milestone', {
      method: 'POST',
      body: JSON.stringify({ milestone_id: milestoneId }),
    }),
};

// ── Roadmap ──
export const roadmapAPI = {
  generateNextLevel: (reportId) =>
    request('/roadmap/generate-next-level', {
      method: 'POST',
      body: JSON.stringify({ report_id: reportId }),
    }),

  chat: (reportId, message) =>
    request('/roadmap/chat', {
      method: 'POST',
      body: JSON.stringify({ report_id: reportId, message }),
    }),
};

// ── Agent Chat ──
export const agentChatAPI = {
  ask: (reportId, agent, question) =>
    request('/agent-chat', {
      method: 'POST',
      body: JSON.stringify({ report_id: reportId, agent, question }),
    }),
};

// ── Business Health ──
export const healthAPI = {
  get: (reportId) => request(`/business-health/${reportId}`),
};

// ── Timeline ──
export const timelineAPI = {
  get: (reportId) => request(`/timeline/${reportId}`),
};

// ── Changes ──
export const changeAPI = {
  list: (reportId) => request(`/changes/${reportId}`),

  updateStatus: (changeId, status) =>
    request('/change-status', {
      method: 'POST',
      body: JSON.stringify({ change_id: changeId, status }),
    }),
};
