import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider, useAuth } from './AuthContext';
import Login from './pages/Login';
import CustomerRegister from './pages/CustomerRegister';
import RestaurantRegister from './pages/RestaurantRegister';
import DeliveryManRegister from './pages/DeliveryManRegister';
import CustomerDashboard from './pages/CustomerDashboard';
import RestaurantDashboard from './pages/RestaurantDashboard';
import DeliveryManDashboard from './pages/DeliveryManDashboard';
import AdminDashboard from './pages/AdminDashboard';
import './App.css';

const ProtectedRoute = ({ children, allowedRoles }) => {
  const { user, loading } = useAuth();

  if (loading) {
    return <div>Loading...</div>;
  }

  if (!user) {
    return <Navigate to="/login" />;
  }

  if (allowedRoles && !allowedRoles.includes(user.role)) {
    return <Navigate to="/login" />;
  }

  return children;
};

function AppRoutes() {
  const { user } = useAuth();

  return (
    <Routes>
      <Route path="/login" element={user ? <Navigate to="/" /> : <Login />} />
      <Route path="/register/customer" element={<CustomerRegister />} />
      <Route path="/register/restaurant" element={<RestaurantRegister />} />
      <Route path="/register/deliveryman" element={<DeliveryManRegister />} />

      <Route
        path="/"
        element={
          user ? (
            user.role === 'CUSTOMER' ? <Navigate to="/customer" /> :
            user.role === 'RESTAURANT' ? <Navigate to="/restaurant" /> :
            user.role === 'DELIVERYMAN' ? <Navigate to="/delivery" /> :
            user.role === 'ADMIN' ? <Navigate to="/admin" /> :
            <Navigate to="/login" />
          ) : (
            <Navigate to="/login" />
          )
        }
      />

      <Route
        path="/customer/*"
        element={
          <ProtectedRoute allowedRoles={['CUSTOMER']}>
            <CustomerDashboard />
          </ProtectedRoute>
        }
      />

      <Route
        path="/restaurant/*"
        element={
          <ProtectedRoute allowedRoles={['RESTAURANT']}>
            <RestaurantDashboard />
          </ProtectedRoute>
        }
      />

      <Route
        path="/delivery/*"
        element={
          <ProtectedRoute allowedRoles={['DELIVERYMAN']}>
            <DeliveryManDashboard />
          </ProtectedRoute>
        }
      />

      <Route
        path="/admin/*"
        element={
          <ProtectedRoute allowedRoles={['ADMIN']}>
            <AdminDashboard />
          </ProtectedRoute>
        }
      />
    </Routes>
  );
}

function App() {
  return (
    <AuthProvider>
      <Router>
        <AppRoutes />
      </Router>
    </AuthProvider>
  );
}

export default App;
