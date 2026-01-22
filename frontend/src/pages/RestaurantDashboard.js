import React, { useState, useEffect } from 'react';
import { Routes, Route } from 'react-router-dom';
import { useAuth } from '../AuthContext';
import api from '../api';
import { useToast } from '../components/Toast';

function RestaurantHome() {
  const [orders, setOrders] = useState([]);
  const [products, setProducts] = useState([]);
  const [reviews, setReviews] = useState([]);
  const [restaurantId, setRestaurantId] = useState(null);
  const [newProduct, setNewProduct] = useState({
    name: '',
    description: '',
    price: '',
    is_available: true,
  });
  const { showToast, ToastContainer } = useToast();

  useEffect(() => {
    fetchOrders();
    fetchProducts();
  }, []);

  useEffect(() => {
    if (restaurantId) {
      fetchReviews(restaurantId);
    }
  }, [restaurantId]);

  const fetchOrders = async () => {
    try {
      const response = await api.get('/orders/restaurant/orders/');
      setOrders(response.data);
      if (Array.isArray(response.data) && response.data.length > 0 && !restaurantId) {
        setRestaurantId(response.data[0].restaurant);
      }
    } catch (error) {
      console.error('Error fetching orders:', error);
    }
  };

  const fetchProducts = async () => {
    try {
      const response = await api.get('/restaurants/products/my/');
      setProducts(response.data);
      if (Array.isArray(response.data) && response.data.length > 0 && !restaurantId) {
        setRestaurantId(response.data[0].restaurant);
      }
    } catch (error) {
      console.error('Error fetching products:', error);
    }
  };

  const fetchReviews = async (restId) => {
    try {
      const response = await api.get(`/restaurants/reviews/?restaurant=${restId}`);
      if (Array.isArray(response.data)) {
        setReviews(response.data);
      } else if (response.data && typeof response.data === 'object') {
        setReviews(response.data.results || []);
      } else {
        setReviews([]);
      }
    } catch (error) {
      console.error('Error fetching reviews:', error);
      setReviews([]);
    }
  };

  const handleAcceptOrder = async (orderId) => {
    try {
      await api.post(`/orders/restaurant/${orderId}/accept/`);
      fetchOrders();
      showToast('Παραγγελία αποδεκτή!', 'success');
    } catch (error) {
      console.error('Error accepting order:', error);
      showToast('Σφάλμα κατά την αποδοχή παραγγελίας', 'error');
    }
  };

  const handleDeclineOrder = async (orderId) => {
    try {
      await api.post(`/orders/restaurant/${orderId}/decline/`);
      fetchOrders();
      showToast('Παραγγελία απορρίφθηκε', 'info');
    } catch (error) {
      console.error('Error declining order:', error);
      showToast('Σφάλμα κατά την απόρριψη παραγγελίας', 'error');
    }
  };

  const handleMarkReady = async (orderId) => {
    try {
      await api.post(`/orders/restaurant/${orderId}/ready/`);
      fetchOrders();
      showToast('Παραγγελία έτοιμη για παράδοση!', 'success');
    } catch (error) {
      console.error('Error marking order ready:', error);
      showToast('Σφάλμα κατά τη μαρκάρισμα παραγγελίας ως έτοιμη', 'error');
    }
  };

  const handleAddProduct = async (e) => {
    e.preventDefault();
    try {
      await api.post('/restaurants/products/create/', newProduct);
      setNewProduct({ name: '', description: '', price: '', is_available: true });
      fetchProducts();
    } catch (error) {
      console.error('Error adding product:', error);
    }
  };

  const handleToggleAvailability = async (productId, currentStatus) => {
    try {
      await api.patch(`/restaurants/products/${productId}/update/`, {
        is_available: !currentStatus,
      });
      fetchProducts();
    } catch (error) {
      console.error('Error updating product:', error);
    }
  };

  return (
    <div>
      <ToastContainer />
      <h2>Παραγγελίες</h2>
      {orders.length === 0 ? (
        <p>Δεν υπάρχουν παραγγελίες</p>
      ) : (
        <div>
          {orders.map((order) => (
            <div key={order.id} className="card">
              <h3>Παραγγελία #{order.id}</h3>
              <p>Πελάτης: {order.customer_username}</p>
              <p>Κατάσταση: <span className={`status-badge status-${order.status.toLowerCase()}`}>{order.status}</span></p>
              <p>Σύνολο: €{order.total}</p>
              {order.status === 'PENDING' && (
                <div className="button-group">
                  <button className="btn btn-success" onClick={() => handleAcceptOrder(order.id)}>
                    ✅ Αποδοχή
                  </button>
                  <button className="btn btn-danger" onClick={() => handleDeclineOrder(order.id)}>
                    ❌ Απόρριψη
                  </button>
                </div>
              )}
              {order.status === 'ACCEPTED' && (
                <div className="button-group">
                  <button className="btn btn-success" onClick={() => handleMarkReady(order.id)}>
                    🍽️ Έτοιμο για Παράδοση
                  </button>
                </div>
              )}
              {order.status === 'READY' && (
                <p style={{ color: '#28a745', fontWeight: 'bold', marginTop: '10px' }}>✓ Περιμένει διανομέα</p>
              )}
            </div>
          ))}
        </div>
      )}

      <h2 style={{ marginTop: '40px' }}>Διαχείριση Μενού</h2>
      <div className="card">
        <h3>Προσθήκη Προϊόντος</h3>
        <form onSubmit={handleAddProduct}>
          <div className="form-group">
            <label>Όνομα</label>
            <input
              type="text"
              value={newProduct.name}
              onChange={(e) => setNewProduct({ ...newProduct, name: e.target.value })}
              required
            />
          </div>
          <div className="form-group">
            <label>Περιγραφή</label>
            <textarea
              value={newProduct.description}
              onChange={(e) => setNewProduct({ ...newProduct, description: e.target.value })}
            />
          </div>
          <div className="form-group">
            <label>Τιμή (€)</label>
            <input
              type="number"
              step="0.01"
              value={newProduct.price}
              onChange={(e) => setNewProduct({ ...newProduct, price: e.target.value })}
              required
            />
          </div>
          <button type="submit" className="btn">Προσθήκη</button>
        </form>
      </div>

      <h3>Τα Προϊόντα μου</h3>
      <div className="grid">
        {products.map((product) => (
          <div key={product.id} className="card">
            <h4>{product.name}</h4>
            <p>{product.description}</p>
            <p><strong>€{product.price}</strong></p>
            <p>
              Διαθέσιμο:{' '}
              <span style={{ color: product.is_available ? 'green' : 'red' }}>
                {product.is_available ? 'Ναι' : 'Όχι'}
              </span>
            </p>
            <button
              className="btn btn-secondary"
              onClick={() => handleToggleAvailability(product.id, product.is_available)}
            >
              {product.is_available ? 'Απενεργοποίηση' : 'Ενεργοποίηση'}
            </button>
          </div>
        ))}
      </div>

      <h2 style={{ marginTop: '40px' }}>⭐ Κριτικές Πελατών</h2>
      {reviews.length === 0 ? (
        <p>Δεν υπάρχουν κριτικές ακόμη.</p>
      ) : (
        <div className="grid">
          {reviews.map((rev) => (
            <div key={rev.id} className="card">
              <div style={{ fontWeight: 'bold' }}>{'★'.repeat(rev.rating)}{'☆'.repeat(5 - rev.rating)}</div>
              <div style={{ fontSize: '14px', color: '#555' }}>από {rev.customer_username || 'Πελάτης'}</div>
              <p style={{ marginTop: '6px' }}>{rev.comment || 'Χωρίς σχόλιο'}</p>
              {rev.restaurant_reply && (
                <div style={{ marginTop: '8px', padding: '8px', background: '#f8f9fa', borderRadius: '6px', fontSize: '14px' }}>
                  <strong>Απάντηση καταστήματος:</strong>
                  <div>{rev.restaurant_reply}</div>
                </div>
              )}
              <div style={{ fontSize: '12px', color: '#777', marginTop: '6px' }}>{new Date(rev.created_at).toLocaleDateString()}</div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

function RestaurantDashboard() {
  const { logout, user } = useAuth();

  return (
    <div>
      <div className="navbar">
        <div className="navbar-content">
          <h1>🍕 Ihungry - Restaurant</h1>
          <div>
            <span style={{ marginRight: '20px' }}>Γεια σου, {user?.username}!</span>
            <button onClick={logout}>Αποσύνδεση</button>
          </div>
        </div>
      </div>
      <div className="container">
        <Routes>
          <Route path="/" element={<RestaurantHome />} />
        </Routes>
      </div>
    </div>
  );
}

export default RestaurantDashboard;
