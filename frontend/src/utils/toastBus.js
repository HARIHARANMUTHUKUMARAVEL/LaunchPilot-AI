// Simple pub/sub so modules outside React (e.g. api.js) can trigger toasts
// without needing access to context/hooks.
let listeners = [];

export function subscribe(listener) {
  listeners.push(listener);
  return () => {
    listeners = listeners.filter((l) => l !== listener);
  };
}

function emit(toast) {
  listeners.forEach((listener) => listener(toast));
}

export const toastBus = {
  success: (message) => emit({ type: 'success', message }),
  error: (message) => emit({ type: 'error', message }),
  info: (message) => emit({ type: 'info', message }),
  warning: (message) => emit({ type: 'warning', message }),
};
