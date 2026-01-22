import React, { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { useAuth } from '../AuthContext';

function Login() {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const { login } = useAuth();
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');

    const result = await login(username, password);

    if (result.success) {
      const user = result.user;
      if (user.role === 'CUSTOMER') navigate('/customer');
      else if (user.role === 'RESTAURANT') navigate('/restaurant');
      else if (user.role === 'DELIVERYMAN') navigate('/delivery');
      else if (user.role === 'ADMIN') navigate('/admin');
    } else {
      setError(result.error);
    }
  };

  return (
    <div className="auth-container">
      <h1 style={{ textAlign: 'center', marginBottom: '10px', color: '#ff6b6b' }}>🍕 Ihungry</h1>
      <h2>Σύνδεση</h2>
      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label>Username</label>
          <input
            type="text"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
            required
          />
        </div>
        <div className="form-group">
          <label>Password</label>
          <input
            type="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
          />
        </div>
        {error && <div className="error">{error}</div>}
        <button type="submit" className="btn">Σύνδεση</button>
      </form>
      <div className="link">
        <p>Δεν έχετε λογαριασμό;</p>
        <Link to="/register/customer">Εγγραφή ως Πελάτης</Link> |{' '}
        <Link to="/register/restaurant">Εγγραφή ως Εστιατόριο</Link> |{' '}
        <Link to="/register/deliveryman">Εγγραφή ως Διανομέας</Link>
      </div>
    </div>
  );
}

export default Login;
