import React, { useState, useEffect } from 'react';
import { Routes, Route, Link, useParams } from 'react-router-dom';
import { useAuth } from '../AuthContext';
import api from '../api';
import { useToast } from '../components/Toast';

function CustomerHome() {
  const [restaurants, setRestaurants] = useState([]);
  const [orders, setOrders] = useState([]);
  const [tickets, setTickets] = useState([]);
  const [newTicket, setNewTicket] = useState({ subject: '', description: '', order: '' });
  const [messageInputs, setMessageInputs] = useState({});
  const [loading, setLoading] = useState(true);
  const { showToast, ToastContainer } = useToast();

  useEffect(() => {
    fetchRestaurants();
    fetchOrders();
    fetchTickets();
  }, []);

  const fetchRestaurants = async () => {
    try {
      const response = await api.get('/restaurants/');
      if (Array.isArray(response.data)) {
        setRestaurants(response.data);
      } else if (response.data && typeof response.data === 'object') {
        setRestaurants(response.data.results || []);
      } else {
        setRestaurants([]);
      }
    } catch (error) {
      console.error('Error fetching restaurants:', error);
      setRestaurants([]);
    } finally {
      setLoading(false);
    }
  };

  const fetchOrders = async () => {
    try {
      const response = await api.get('/orders/my-orders/');
      if (Array.isArray(response.data)) {
        setOrders(response.data);
      } else if (response.data && typeof response.data === 'object') {
        setOrders(response.data.results || []);
      } else {
        setOrders([]);
      }
    } catch (error) {
      console.error('Error fetching orders:', error);
      setOrders([]);
    }
  };

  const fetchTickets = async () => {
    try {
      const response = await api.get('/support/tickets/');
      setTickets(Array.isArray(response.data) ? response.data : []);
    } catch (error) {
      console.error('Error fetching tickets:', error);
      setTickets([]);
    }
  };

  const handleCreateTicket = async () => {
    if (!newTicket.subject.trim() || !newTicket.description.trim()) {
      showToast('Συμπληρώστε θέμα και περιγραφή', 'error');
      return;
    }
    try {
      const orderValue = newTicket.order && newTicket.order.trim() ? parseInt(newTicket.order, 10) : null;
      await api.post('/support/tickets/create/', {
        subject: newTicket.subject,
        description: newTicket.description,
        order: orderValue,
      });
      setNewTicket({ subject: '', description: '', order: '' });
      fetchTickets();
      showToast('Το αίτημα υποβλήθηκε', 'success');
    } catch (error) {
      console.error('Error creating ticket:', error.response?.data || error.message);
      const errorMsg = error.response?.data ? 
        (typeof error.response.data === 'string' ? error.response.data : 
         Object.entries(error.response.data).map(([k,v]) => `${k}: ${Array.isArray(v) ? v.join(', ') : v}`).join(' | ')) 
        : error.message;
      showToast('Σφάλμα: ' + errorMsg, 'error');
    }
  };

  const handleSendMessage = async (ticketId) => {
    const message = messageInputs[ticketId] || '';
    if (!message.trim()) {
      showToast('Γράψτε μήνυμα', 'error');
      return;
    }
    try {
      await api.post(`/support/tickets/${ticketId}/messages/`, { message });
      setMessageInputs((prev) => ({ ...prev, [ticketId]: '' }));
      fetchTickets();
    } catch (error) {
      console.error('Error sending message:', error.response?.data || error.message);
      const errorMsg = error.response?.data ? 
        (typeof error.response.data === 'string' ? error.response.data : 
         Object.entries(error.response.data).map(([k,v]) => `${k}: ${Array.isArray(v) ? v.join(', ') : v}`).join(' | ')) 
        : error.message;
      showToast('Σφάλμα: ' + errorMsg, 'error');
    }
  };

  if (loading) {
    return <div style={{ padding: '20px' }}>Φόρτωση...</div>;
  }

  return (
    <div style={{ padding: '20px' }}>
      <ToastContainer />
      <h2>🍽️ Διαθέσιμα Εστιατόρια</h2>
      {restaurants.length === 0 ? (
        <p>Δεν υπάρχουν διαθέσιμα εστιατόρια αυτή τη στιγμή</p>
      ) : (
        <div className="grid" style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(300px, 1fr))', gap: '20px', marginBottom: '40px' }}>
          {restaurants.map((restaurant) => (
            <div key={restaurant.id} className="card" style={{ border: '1px solid #ddd', padding: '15px', borderRadius: '8px' }}>
              <h3>{restaurant.user?.username || restaurant.name}</h3>
              <p>📍 {restaurant.location || 'Τοποθεσία'}</p>
              <p>⭐ {restaurant.average_rating || 'N/A'} ({restaurant.total_reviews || 0} κριτικές)</p>
              <Link to={`/customer/restaurant/${restaurant.id}`}>
                <button className="btn" style={{ backgroundColor: '#007bff', color: 'white', padding: '8px 16px', border: 'none', borderRadius: '4px', cursor: 'pointer' }}>
                  Δες Μενού & Παράγγειλε
                </button>
              </Link>
            </div>
          ))}
        </div>
      )}

      <h2 style={{ marginTop: '40px' }}>📦 Οι Παραγγελίες μου</h2>
      {orders.length === 0 ? (
        <p>Δεν έχετε κάνει παραγγελίες ακόμα</p>
      ) : (
        <div>
          {orders.map((order) => (
            <div key={order.id} className="card" style={{ border: '1px solid #ddd', padding: '15px', marginBottom: '15px', borderRadius: '8px' }}>
              <h3>Παραγγελία #{order.id}</h3>
              <p>Εστιατόριο: <strong>{order.restaurant_name || 'N/A'}</strong></p>
              <p>Κατάσταση: <span style={{ padding: '4px 8px', backgroundColor: '#007bff', color: 'white', borderRadius: '4px' }}>{order.status}</span></p>
              <p>💰 Σύνολο: €{order.total}</p>
              {order.status === 'DELIVERED' && (
                <div style={{ marginTop: '10px', borderTop: '1px solid #eee', paddingTop: '10px' }}>
                  <h4>Αξιολόγηση Καταστήματος</h4>
                  <div style={{ display: 'flex', gap: '8px', alignItems: 'center', flexWrap: 'wrap' }}>
                    {[1,2,3,4,5].map((star) => {
                      const current = messageInputs[`review_${order.id}`]?.rating || 0;
                      const isActive = current === star;
                      return (
                        <button
                          key={star}
                          type="button"
                          className="btn"
                          style={{
                            padding: '6px 10px',
                            backgroundColor: isActive ? '#ffc107' : '#f1f3f5',
                            color: isActive ? '#212529' : '#333',
                            border: isActive ? '1px solid #e0a800' : '1px solid transparent',
                            cursor: 'pointer'
                          }}
                          onClick={() => setMessageInputs((prev) => ({
                            ...prev,
                            [`review_${order.id}`]: {
                              rating: star,
                              comment: (prev[`review_${order.id}`]?.comment) || ''
                            }
                          }))}
                        >
                          {star} ★
                        </button>
                      );
                    })}
                  </div>
                  <textarea
                    rows="2"
                    placeholder="Σχόλιο (προαιρετικό)"
                    value={messageInputs[`review_${order.id}`]?.comment || ''}
                    onChange={(e) => setMessageInputs((prev) => ({ ...prev, [`review_${order.id}`]: { rating: prev[`review_${order.id}`]?.rating || 5, comment: e.target.value } }))}
                    style={{ width: '100%', marginTop: '8px', padding: '8px', borderRadius: '6px', border: '1px solid #ccc' }}
                  />
                  <button
                    type="button"
                    className="btn btn-success"
                    style={{ marginTop: '8px' }}
                    onClick={async () => {
                      const form = messageInputs[`review_${order.id}`] || { rating: 5, comment: '' };
                      try {
                        await api.post('/restaurants/reviews/create/', {
                          restaurant: order.restaurant,
                          order: order.id,
                          rating: form.rating || 5,
                          comment: form.comment || '',
                        });
                        showToast('Ευχαριστούμε για την αξιολόγηση!', 'success');
                        setMessageInputs((prev) => ({ ...prev, [`review_${order.id}`]: { rating: 5, comment: '' } }));
                      } catch (error) {
                        console.error('Review error:', error.response?.data || error.message);
                        const errorMsg = error.response?.data ? 
                          (typeof error.response.data === 'string' ? error.response.data : 
                           Object.entries(error.response.data).map(([k,v]) => `${k}: ${Array.isArray(v) ? v.join(', ') : v}`).join(' | ')) 
                          : error.message;
                        showToast('Σφάλμα: ' + errorMsg, 'error');
                      }
                    }}
                  >
                    Υποβολή Αξιολόγησης
                  </button>
                </div>
              )}
            </div>
          ))}
        </div>
      )}

      <h2 style={{ marginTop: '40px' }}>💬 Υποστήριξη</h2>
      <div className="card" style={{ border: '1px solid #ddd', padding: '15px', borderRadius: '8px', marginBottom: '20px' }}>
        <h4>Νέο αίτημα</h4>
        <input
          type="text"
          placeholder="Θέμα"
          value={newTicket.subject}
          onChange={(e) => setNewTicket({ ...newTicket, subject: e.target.value })}
          style={{ width: '100%', padding: '8px', borderRadius: '6px', border: '1px solid #ccc', marginBottom: '8px' }}
        />
        <textarea
          rows="3"
          placeholder="Περιγραφή"
          value={newTicket.description}
          onChange={(e) => setNewTicket({ ...newTicket, description: e.target.value })}
          style={{ width: '100%', padding: '8px', borderRadius: '6px', border: '1px solid #ccc', marginBottom: '8px' }}
        />
        <select
          value={newTicket.order}
          onChange={(e) => setNewTicket({ ...newTicket, order: e.target.value })}
          style={{ width: '100%', padding: '8px', borderRadius: '6px', border: '1px solid #ccc', marginBottom: '8px' }}
        >
          <option value="">-- Επιλέξτε παραγγελία (προαιρετικό) --</option>
          {orders.map((order) => (
            <option key={order.id} value={order.id}>
              Παραγγελία #{order.id} - {order.restaurant_name} (€{order.total})
            </option>
          ))}
        </select>
        <button className="btn btn-success" onClick={handleCreateTicket}>Υποβολή</button>
      </div>

      {tickets.length === 0 ? (
        <p>Δεν έχετε ανοίξει αιτήματα υποστήριξης.</p>
      ) : (
        tickets.map((ticket) => (
          <div key={ticket.id} className="card" style={{ border: '1px solid #ddd', padding: '15px', borderRadius: '8px', marginBottom: '15px' }}>
            <h4>#{ticket.id} - {ticket.subject}</h4>
            <p style={{ marginBottom: '6px' }}>Κατάσταση: {ticket.status}</p>
            <p style={{ marginBottom: '10px' }}>Περιγραφή: {ticket.description}</p>
            <div style={{ background: '#f8f9fa', borderRadius: '6px', padding: '10px' }}>
              <strong>Μηνύματα</strong>
              {ticket.messages?.length ? (
                ticket.messages.map((msg) => (
                  <div key={msg.id} style={{ marginTop: '8px', padding: '8px', borderRadius: '6px', background: msg.is_staff_reply ? '#e8f7ff' : '#fff' }}>
                    <div style={{ fontSize: '12px', color: '#666' }}>{msg.sender_username} • {new Date(msg.created_at).toLocaleString()}</div>
                    <div>{msg.message}</div>
                  </div>
                ))
              ) : (
                <p style={{ marginTop: '8px' }}>Δεν υπάρχουν μηνύματα ακόμη.</p>
              )}
              <div style={{ display: 'flex', gap: '8px', marginTop: '10px', flexWrap: 'wrap' }}>
                <input
                  type="text"
                  placeholder="Το μήνυμά σας"
                  value={messageInputs[ticket.id] || ''}
                  onChange={(e) => setMessageInputs((prev) => ({ ...prev, [ticket.id]: e.target.value }))}
                  style={{ flex: 1, minWidth: '200px', padding: '8px', borderRadius: '6px', border: '1px solid #ccc' }}
                />
                <button className="btn" onClick={() => handleSendMessage(ticket.id)}>Αποστολή</button>
              </div>
            </div>
          </div>
        ))
      )}
    </div>
  );
}

function RestaurantMenu() {
  const { restaurantId } = useParams();
  const [restaurant, setRestaurant] = useState(null);
  const [products, setProducts] = useState([]);
  const [reviews, setReviews] = useState([]);
  const [cart, setCart] = useState({});
  const [savedAddresses, setSavedAddresses] = useState([]);
  const [selectedSavedAddress, setSelectedSavedAddress] = useState('');
  const [deliveryAddress, setDeliveryAddress] = useState('');
  const [loading, setLoading] = useState(true);
  const { showToast, ToastContainer } = useToast();

  useEffect(() => {
    fetchRestaurantDetails();
    fetchReviews();
    fetchProfileAddress();
  }, [restaurantId]);

  const fetchRestaurantDetails = async () => {
    try {
      const response = await api.get(`/restaurants/${restaurantId}/`);
      setRestaurant(response.data);
      
      if (response.data.products && Array.isArray(response.data.products)) {
        setProducts(response.data.products);
      } else {
        setProducts(response.data.menu || []);
      }
    } catch (error) {
      console.error('Error fetching restaurant details:', error);
    } finally {
      setLoading(false);
    }
  };

  const fetchProfileAddress = async () => {
    try {
      const response = await api.get('/users/profile/');
      const addr = response.data?.customer_profile?.address;
      const doorbell = response.data?.customer_profile?.doorbell;
      if (addr) {
        const label = doorbell ? `${addr} (κουδούνι: ${doorbell})` : addr;
        setSavedAddresses([label]);
        setSelectedSavedAddress(label);
        setDeliveryAddress(addr);
      }
    } catch (error) {
      console.error('Error fetching profile address:', error);
    }
  };

  const fetchReviews = async () => {
    try {
      const response = await api.get(`/restaurants/reviews/?restaurant=${restaurantId}`);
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

  const addToCart = (product) => {
    setCart((prevCart) => ({
      ...prevCart,
      [product.id]: (prevCart[product.id] || 0) + 1,
    }));
  };

  const removeFromCart = (productId) => {
    setCart((prevCart) => {
      const newCart = { ...prevCart };
      if (newCart[productId] > 1) {
        newCart[productId] -= 1;
      } else {
        delete newCart[productId];
      }
      return newCart;
    });
  };

  const getTotalPrice = () => {
    return Object.entries(cart).reduce((total, [productId, quantity]) => {
      const product = products.find((p) => p.id === parseInt(productId));
      return total + (product?.price || 0) * quantity;
    }, 0);
  };

  const handleSubmitOrder = async () => {
    if (Object.keys(cart).length === 0) {
      showToast('Επιλέξτε τουλάχιστον ένα προϊόν!', 'error');
      return;
    }

    if (!deliveryAddress.trim()) {
      showToast('Εισάγετε τη διεύθυνση παράδοσης!', 'error');
      return;
    }

    const items = Object.entries(cart).map(([productId, quantity]) => ({
      product: parseInt(productId),
      quantity,
      special_instructions: ''
    }));

    try {
      const response = await api.post('/orders/create/', {
        restaurant: parseInt(restaurantId),
        items: items,
        delivery_address: deliveryAddress,
        delivery_instructions: '',
        tip: 0
      });
      showToast('Παραγγελία δημιουργήθηκε με επιτυχία! ID: ' + response.data.id, 'success');
      setCart({});
      setDeliveryAddress('');
      window.location.href = '/customer';
    } catch (error) {
      console.error('Order error:', error.response?.data);
      showToast('Σφάλμα: ' + JSON.stringify(error.response?.data || error.message), 'error');
    }
  };

  if (loading) {
    return <div style={{ padding: '20px' }}>Φόρτωση...</div>;
  }

  return (
    <div style={{ padding: '20px' }}>
      <ToastContainer />
      <Link to="/customer">← Πίσω στα εστιατόρια</Link>
      
      <h2>{restaurant?.user?.username || restaurant?.name || 'Εστιατόριο'}</h2>
      <p>{restaurant?.location || ''}</p>

      <h3>Μενού</h3>
      {products.length === 0 ? (
        <p>Δεν υπάρχουν διαθέσιμα προϊόντα</p>
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(250px, 1fr))', gap: '15px', marginBottom: '30px' }}>
          {products.map((product) => (
            <div key={product.id} style={{ border: '1px solid #ddd', padding: '15px', borderRadius: '8px' }}>
              <h4>{product.name}</h4>
              <p>{product.description || 'Χωρίς περιγραφή'}</p>
              <p style={{ fontSize: '18px', fontWeight: 'bold', color: '#28a745' }}>€{product.price}</p>
              <button
                onClick={() => addToCart(product)}
                style={{ backgroundColor: '#28a745', color: 'white', padding: '8px 16px', border: 'none', borderRadius: '4px', cursor: 'pointer', width: '100%' }}
              >
                ➕ Προσθήκη στο Καλάθι
              </button>
            </div>
          ))}
        </div>
      )}

      <h3 style={{ marginTop: '20px' }}>⭐ Κριτικές Πελατών</h3>
      {reviews.length === 0 ? (
        <p>Δεν υπάρχουν κριτικές ακόμη.</p>
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: '12px', marginBottom: '20px' }}>
          {reviews.map((rev) => (
            <div key={rev.id} className="card" style={{ padding: '12px', border: '1px solid #eee' }}>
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

      <div style={{ backgroundColor: '#f8f9fa', padding: '20px', borderRadius: '8px', position: 'fixed', bottom: 0, left: 0, right: 0 }}>
        <h3>🛒 Καλάθι</h3>
        {Object.keys(cart).length === 0 ? (
          <p>Το καλάθι σας είναι άδειο</p>
        ) : (
          <div>
            {Object.entries(cart).map(([productId, quantity]) => {
              const product = products.find((p) => p.id === parseInt(productId));
              return (
                <div key={productId} style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '10px' }}>
                  <span>{product?.name} x{quantity}</span>
                  <div>
                    <span style={{ marginRight: '10px' }}>€{(product?.price || 0) * quantity}</span>
                    <button
                      onClick={() => removeFromCart(parseInt(productId))}
                      style={{ backgroundColor: '#dc3545', color: 'white', padding: '4px 8px', border: 'none', borderRadius: '4px', cursor: 'pointer' }}
                    >
                      Αφαίρεση
                    </button>
                  </div>
                </div>
              );
            })}
            <div style={{ borderTop: '1px solid #ddd', paddingTop: '10px', marginTop: '10px' }}>
              <div style={{ marginBottom: '15px' }}>
                <label style={{ display: 'block', marginBottom: '5px', fontWeight: 'bold' }}>📍 Διεύθυνση Παράδοσης:</label>
                {savedAddresses.length > 0 && (
                  <select
                    value={selectedSavedAddress}
                    onChange={(e) => {
                      const val = e.target.value;
                      setSelectedSavedAddress(val);
                      if (val) {
                        const clean = val.split(' (κουδούνι')[0];
                        setDeliveryAddress(clean);
                      }
                    }}
                    style={{ width: '100%', padding: '8px', borderRadius: '4px', border: '1px solid #ccc', marginBottom: '8px' }}
                  >
                    <option value="">Άλλη διεύθυνση...</option>
                    {savedAddresses.map((addr, idx) => (
                      <option key={idx} value={addr}>{addr}</option>
                    ))}
                  </select>
                )}
                <input
                  type="text"
                  value={deliveryAddress}
                  onChange={(e) => {
                    setDeliveryAddress(e.target.value);
                    setSelectedSavedAddress('');
                  }}
                  placeholder="Εισάγετε τη διεύθυνσή σας"
                  style={{ width: '100%', padding: '8px', borderRadius: '4px', border: '1px solid #ccc' }}
                />
              </div>
              <div style={{ borderTop: '1px solid #ddd', paddingTop: '10px', marginTop: '10px' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '5px' }}>
                  <span>Υποσύνολο προϊόντων:</span>
                  <span>€{getTotalPrice().toFixed(2)}</span>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '5px' }}>
                  <span>Έξοδα παράδοσης:</span>
                  <span>€1.00</span>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between', fontWeight: 'bold', fontSize: '18px', marginTop: '8px', paddingTop: '8px', borderTop: '1px solid #ddd' }}>
                  <span>Τελικό Σύνολο:</span>
                  <span>€{(getTotalPrice() + 1.00).toFixed(2)}</span>
                </div>
              </div>
              <button
                onClick={handleSubmitOrder}
                style={{ backgroundColor: '#007bff', color: 'white', padding: '10px 20px', border: 'none', borderRadius: '4px', cursor: 'pointer', width: '100%', marginTop: '10px' }}
              >
                ✅ Ολοκλήρωση Παραγγελίας
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

function CustomerProfile() {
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
      <Link to="/customer">← Πίσω</Link>
      <h2 style={{ marginTop: '20px' }}>👤 Το Προφίλ μου</h2>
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
          {profileData.customer_profile && (
            <>
              <div style={{ marginBottom: '15px' }}>
                <strong>Διεύθυνση:</strong> {profileData.customer_profile.address}
              </div>
              <div style={{ marginBottom: '15px' }}>
                <strong>Κουδούνι:</strong> {profileData.customer_profile.doorbell || 'Δεν έχει οριστεί'}
              </div>
            </>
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

function CustomerDashboard() {
  const { logout, user } = useAuth();

  return (
    <div>
      <div style={{ backgroundColor: '#f8f9fa', padding: '15px', borderBottom: '1px solid #ddd' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', maxWidth: '1200px', margin: '0 auto' }}>
          <h1>🍕 Ihungry</h1>
          <div>
            <Link to="/customer/profile" style={{ marginRight: '15px', textDecoration: 'none', color: '#007bff' }}>
              👤 Προφίλ
            </Link>
            <button onClick={logout} style={{ backgroundColor: '#dc3545', color: 'white', padding: '8px 16px', border: 'none', borderRadius: '4px', cursor: 'pointer' }}>
              Αποσύνδεση
            </button>
          </div>
        </div>
      </div>
      <div style={{ maxWidth: '1200px', margin: '0 auto' }}>
        <Routes>
          <Route path="/" element={<CustomerHome />} />
          <Route path="/restaurant/:restaurantId" element={<RestaurantMenu />} />
          <Route path="/profile" element={<CustomerProfile />} />
        </Routes>
      </div>
    </div>
  );
}

export default CustomerDashboard;
