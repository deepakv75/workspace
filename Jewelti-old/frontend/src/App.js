import React from 'react';
import { BrowserRouter as Router, Route, Routes } from 'react-router-dom'; // Note: Import Routes instead of Switch
import Header from './components/Header';
import Footer from './components/Footer';
import Home from './pages/Home';
import NFTDetail from './pages/NFTDetail';
import NotFound from './pages/NotFound';

const App = () => {
  return (
    <Router>
      <div>
        <Header />
        <main>
          {/* Use Routes instead of Switch */}
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/nft/:id" element={<NFTDetail />} />
            <Route path="*" element={<NotFound />} />
          </Routes>
        </main>
        <Footer />
      </div>
    </Router>
  );
};

export default App;
