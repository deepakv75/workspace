import React from 'react';
import Header from '../components/Header';
import ImageSlider from '../components/ImageSlider';
import Benefits from '../components/Benefits';
import Footer from '../components/Footer';

const HomePage = () => {
  return (
    <div className="App">
      <Header />
      <ImageSlider />
      <Benefits />
      <Footer />
    </div>
  );
};

export default HomePage;
