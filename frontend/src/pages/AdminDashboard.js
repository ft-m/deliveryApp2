import React, { useState, useEffect } from 'react';
import { Routes, Route } from 'react-router-dom';
import { useAuth } from '../AuthContext';
import api from '../api';
import { useToast } from '../components/Toast';

function AdminHome() {
  const [tickets, setTickets] = useState([]);
  const [messageInputs, setMessageInputs] = useState({});
  const { showToast, ToastContainer } = useToast();

  useEffect(() => {
    fetchTickets();
  }, []);

  const fetchTickets = async () => {
    try {
      const response = await api.get('/support/admin/tickets/');
      setTickets(response.data);
    } catch (error) {
      console.error('Error fetching tickets:', error);
    }
  };

  const handleAssignTicket = async (ticketId) => {
    try {
      await api.patch(`/support/admin/tickets/${ticketId}/assign/`);
      fetchTickets();
    } catch (error) {
      console.error('Error assigning ticket:', error);
    }
  };

  const handleUpdateStatus = async (ticketId, status) => {
    try {
      await api.patch(`/support/admin/tickets/${ticketId}/status/`, { status });
      fetchTickets();
    } catch (error) {
      console.error('Error updating ticket status:', error);
    }
  };

  const handleSendReply = async (ticketId) => {
    const message = messageInputs[ticketId] || '';
    if (!message.trim()) {
      showToast('Γράψε απάντηση', 'error');
      return;
    }
    try {
      await api.post(`/support/tickets/${ticketId}/messages/`, { message });
      setMessageInputs((prev) => ({ ...prev, [ticketId]: '' }));
      fetchTickets();
      showToast('Η απάντηση στάλθηκε', 'success');
    } catch (error) {
      console.error('Error sending reply:', error.response?.data || error.message);
      showToast('Σφάλμα: ' + JSON.stringify(error.response?.data || error.message), 'error');
    }
  };

  return (
    <div>
      <ToastContainer />
      <h2>Support Tickets</h2>
      {tickets.length === 0 ? (
        <p>Δεν υπάρχουν tickets</p>
      ) : (
        <div>
          {tickets.map((ticket) => (
            <div key={ticket.id} className="card">
              <h3>Ticket #{ticket.id}: {ticket.subject}</h3>
              <p>Πελάτης: {ticket.customer_username}</p>
              <p>Κατάσταση: {ticket.status}</p>
              <p>Περιγραφή: {ticket.description}</p>
              <div style={{ background: '#f8f9fa', padding: '10px', borderRadius: '8px', marginTop: '10px' }}>
                <strong>Συνομιλία</strong>
                {ticket.messages?.length ? (
                  ticket.messages.map((msg) => (
                    <div key={msg.id} style={{ marginTop: '8px', padding: '8px', borderRadius: '6px', background: msg.is_staff_reply ? '#e8f7ff' : '#fff' }}>
                      <div style={{ fontSize: '12px', color: '#666' }}>{msg.sender_username} • {new Date(msg.created_at).toLocaleString()}</div>
                      <div>{msg.message}</div>
                    </div>
                  ))
                ) : (
                  <p style={{ marginTop: '6px' }}>Δεν υπάρχουν μηνύματα ακόμη.</p>
                )}
                <div style={{ display: 'flex', gap: '8px', marginTop: '10px', flexWrap: 'wrap' }}>
                  <input
                    type="text"
                    placeholder="Απάντηση στον πελάτη"
                    value={messageInputs[ticket.id] || ''}
                    onChange={(e) => setMessageInputs((prev) => ({ ...prev, [ticket.id]: e.target.value }))}
                    style={{ flex: 1, minWidth: '200px', padding: '8px', borderRadius: '6px', border: '1px solid #ccc' }}
                  />
                  <button className="btn" onClick={() => handleSendReply(ticket.id)}>Αποστολή</button>
                </div>
              </div>
              {!ticket.assigned_to && (
                <button className="btn" onClick={() => handleAssignTicket(ticket.id)}>
                  Ανάθεση σε εμένα
                </button>
              )}
              {ticket.assigned_to && (
                <div style={{ marginTop: '10px' }}>
                  <button
                    className="btn btn-secondary"
                    onClick={() => handleUpdateStatus(ticket.id, 'CLOSED')}
                  >
                    Κλείσιμο
                  </button>
                </div>
              )}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

function AdminDashboard() {
  const { logout, user } = useAuth();

  return (
    <div>
      <div className="navbar">
        <div className="navbar-content">
          <h1>🍕 Ihungry - Admin</h1>
          <div>
            <span style={{ marginRight: '20px' }}>Γεια σου, {user?.username}!</span>
            <button onClick={logout}>Αποσύνδεση</button>
          </div>
        </div>
      </div>
      <div className="container">
        <Routes>
          <Route path="/" element={<AdminHome />} />
        </Routes>
      </div>
    </div>
  );
}

export default AdminDashboard;
