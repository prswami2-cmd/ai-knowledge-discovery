import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { Provider } from 'react-redux';
import { store } from '@store/store';
import Navigation from '@components/Navigation/Navigation';
import Dashboard from '@pages/Dashboard';
import Documents from '@pages/Documents';
import Analysis from '@pages/Analysis';
import './App.css';

function App() {
  return (
    <Provider store={store}>
      <Router>
        <Navigation />
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/documents" element={<Documents />} />
          <Route path="/analysis" element={<Analysis />} />
        </Routes>
      </Router>
    </Provider>
  );
}

export default App;
