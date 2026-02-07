import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Home from './pages/Home';
import SearchForm from './pages/SearchForm';
import ProgressView from './pages/ProgressView';
import ResultsView from './pages/ResultsView';

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-[#0c0c0e] text-white">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/search" element={<SearchForm />} />
          <Route path="/progress/:crawlId" element={<ProgressView />} />
          <Route path="/results/:crawlId" element={<ResultsView />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
