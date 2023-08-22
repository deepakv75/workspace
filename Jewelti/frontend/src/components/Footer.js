import React from 'react';
import { Link } from 'react-router-dom';

const Footer = () => {
  return (
    <footer className="py-4 bg-light text-center">
      <div className="container">
        <p>&copy; 2023 Jewelti. All rights reserved.</p>
        <div>
          <Link to="/terms">Terms &amp; Conditions</Link> |{' '}
          <Link to="/about">About Us</Link>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
