import React, { useState, useEffect } from 'react';
import { Routes, Route, Link } from 'react-router-dom';
import { useAuth } from '../AuthContext';
import api from '../api';
import { useToast } from '../components/Toast';

function DeliveryManHome() {
  const [availableOrders, setAvailableOrders] = useState([]);
  const [myOrders, setMyOrders] = useState([]);

  useEffect(() => {
    fetchAvailableOrders();
    fetchMyOrders();
  }, []);

  const fetchAvailableOrders = async () => {
    try {
      const response = await api.get('/orders/delivery/available/');
      setAvailableOrders(response.data);
    } catch (error) {
      console.error('Error fetching available orders:', error);
    }
  };

  const fetchMyOrders = async () => {
    try {
      const response = await api.get('/orders/delivery/my-orders/');
      setMyOrders(response.data);
    } catch (error) {
      console.error('Error fetching my orders:', error);
    }
  };

  const handleAcceptDelivery = async (orderId) => {
    try {
      await api.post(`/orders/delivery/${orderId}/accept/`);
      fetchAvailableOrders();
      fetchMyOrders();
    } catch (error) {
      console.error('Error accepting delivery:', error);
    }
  };

  const handleCompleteDelivery = async (orderId) => {
    try {
      await api.post(`/orders/delivery/${orderId}/complete/`);
      fetchMyOrders();
    } catch (error) {
      console.error('Error completing delivery:', error);
    }
  };

  return (
    <div>
      <h2>Διαθέσιμες Παραγγελίες</h2>
      {availableOrders.length === 0 ? (
        <p>Δεν υπάρχουν διαθέσιμες παραγγελίες</p>
      ) : (
        <div className="grid">
          {availableOrders.map((order) => (
            <div key={order.id} className="card">
              <h3>Παραγγελία #{order.id}</h3>
              <p>Εστιατόριο: {order.restaurant_name}</p>
              <p>Διεύθυνση: {order.delivery_address}</p>
              <p>Σύνολο: €{order.total}</p>
              <button className="btn btn-success" onClick={() => handleAcceptDelivery(order.id)}>
                ✅ Αποδοχή Παράδοσης
              </button>
            </div>
          ))}
        </div>
      )}

      <h2 style={{ marginTop: '40px' }}>Οι Παραδόσεις μου</h2>
      {myOrders.length === 0 ? (
        <p>Δεν έχετε ενεργές παραδόσεις</p>
      ) : (
        <div>
          {myOrders.map((order) => (
            <div key={order.id} className="card">
              <h3>Παραγγελία #{order.id}</h3>
              <p>Εστιατόριο: {order.restaurant_name}</p>
              <p>Πελάτης: {order.customer_username}</p>
              <p>Διεύθυνση: {order.delivery_address}</p>
              {order.delivery_instructions && (
                <p>Οδηγίες: {order.delivery_instructions}</p>
              )}
              <p>Κατάσταση: <span className={`status-badge status-${order.status.toLowerCase()}`}>{order.status}</span></p>
              <p>Σύνολο: €{order.total}</p>
              {order.status === 'PICKED_UP' && (
                <button className="btn btn-success" onClick={() => handleCompleteDelivery(order.id)}>
                  ✅ Ολοκλήρωση Παράδοσης
                </button>
              )}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

function DeliveryManProfile() {
  const [profileData, setProfileData] = useState(null);
  const [loading, setLoading] = useState(true);
  const { logout } = useAuth();
  const { showToast, ToastContainer } = useToast();

  useEffect(() => {
    fetchProfile();
  }, []);

  const fetchProfile = async () => {
    try {
      const response = await api.get('/users/profile/');
      setProfileData(response.data);
    } catch (error) {
      console.error('Error fetching profile:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleDeleteAccount = async () => {
    if (!window.confirm('Είστε σίγουροι ότι θέλετε να διαγράψετε τον λογαριασμό σας; Αυτή η ενέργεια δεν μπορεί να αναιρεθεί.')) {
      return;
    }
    try {
      await api.delete('/users/profile/delete/');
      showToast('Ο λογαριασμός σας διαγράφηκε επιτυχώς.', 'success');
      logout();
    } catch (error) {
      console.error('Error deleting account:', error.response?.data || error.message);
      showToast('Σφάλμα κατά τη διαγραφή: ' + JSON.stringify(error.response?.data || error.message), 'error');
    }
  };

  if (loading) {
    return <div style={{ padding: '20px' }}>Φόρτωση...</div>;
  }

  return (
    <div style={{ padding: '20px' }}>
      <ToastContainer />
      <h2>👤 Το Προφίλ μου</h2>
      {profileData && (
        <div className="card" style={{ marginTop: '20px', padding: '20px' }}>
          <div style={{ marginBottom: '15px' }}>
            <strong>Username:</strong> {profileData.username}
          </div>
          <div style={{ marginBottom: '15px' }}>
            <strong>Email:</strong> {profileData.email}
          </div>
          <div style={{ marginBottom: '15px' }}>
            <strong>Τηλέφωνο:</strong> {profileData.phone_number || 'Δεν έχει οριστεί'}
          </div>
          <div style={{ marginBottom: '15px' }}>
            <strong>Ρόλος:</strong> {profileData.role}
          </div>
          {profileData.deliveryman_profile && (
            <div style={{ marginBottom: '15px' }}>
              <strong>Μέσο μεταφοράς:</strong> {profileData.deliveryman_profile.vehicle_type || 'Δεν έχει οριστεί'}
            </div>
          )}
          <div style={{ marginTop: '30px', paddingTop: '20px', borderTop: '1px solid #ddd' }}>
            <h4 style={{ color: '#dc3545' }}>Προσοχή</h4>
            <p style={{ fontSize: '14px', color: '#666' }}>Η διαγραφή του λογαριασμού σας θα αφαιρέσει μόνιμα όλα τα δεδομένα σας.</p>
            <button
              className="btn btn-danger"
              onClick={handleDeleteAccount}
              style={{ marginTop: '10px' }}
            >
              Διαγραφή Λογαριασμού
            </button>
          </div>
        </div>
      )}
    </div>
  );
}

function DeliveryManDashboard() {
  const { logout, user } = useAuth();

  return (
    <div>
      <div className="navbar">
        <div className="navbar-content">
          <h1>🍕 Ihungry - Delivery</h1>
          <div>
            <Link to="/delivery/profile" style={{ marginRight: '15px', textDecoration: 'none', color: '#007bff' }}>
              👤 Προφίλ
            </Link>
            <button onClick={logout}>Αποσύνδεση</button>
          </div>
        </div>
      </div>
      <div className="container">
        <Routes>
          <Route path="/" element={<DeliveryManHome />} />
          <Route path="/profile" element={<DeliveryManProfile />} />
        </Routes>
      </div>
    </div>
  );
}

export default DeliveryManDashboard;
