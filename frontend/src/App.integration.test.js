import { render, screen, waitFor } from '@testing-library/react';
import '@testing-library/jest-dom';

import App from './App';
import api from './api';

jest.mock('./api', () => ({
  __esModule: true,
  default: {
    get: jest.fn().mockResolvedValue({ data: [] }),
    post: jest.fn(),
    patch: jest.fn(),
    delete: jest.fn(),
    interceptors: {
      request: { use: jest.fn() },
      response: { use: jest.fn() },
    },
  },
}));

describe('App integration', () => {
  beforeEach(() => {
    localStorage.clear();
    api.get.mockImplementation(() => Promise.resolve({ data: [] }));
    api.post.mockImplementation(() => Promise.resolve({ data: {} }));
    api.patch.mockImplementation(() => Promise.resolve({ data: {} }));
    api.delete.mockImplementation(() => Promise.resolve({ data: {} }));
  });

  it('redirects unauthenticated user from /customer to /login', async () => {
    window.history.pushState({}, '', '/customer');
    render(<App />);

    await waitFor(() => {
      expect(screen.getByRole('heading', { name: 'Σύνδεση' })).toBeInTheDocument();
    });

    expect(window.location.pathname).toBe('/login');
  });

  it('redirects CUSTOMER user away from /admin to /customer', async () => {
    localStorage.setItem('user', JSON.stringify({ username: 'c1', role: 'CUSTOMER' }));
    window.history.pushState({}, '', '/admin');
    render(<App />);

    await waitFor(() => {
      expect(screen.getByRole('heading', { name: '🍽️ Διαθέσιμα Εστιατόρια' })).toBeInTheDocument();
    });

    expect(window.location.pathname).toBe('/customer');
  });

  it('renders admin dashboard for ADMIN user on /admin', async () => {
    localStorage.setItem('user', JSON.stringify({ username: 'admin', role: 'ADMIN' }));
    window.history.pushState({}, '', '/admin');
    render(<App />);

    await waitFor(() => {
      expect(screen.getByRole('heading', { name: 'Support Tickets' })).toBeInTheDocument();
    });

    expect(window.location.pathname).toBe('/admin');
  });
});