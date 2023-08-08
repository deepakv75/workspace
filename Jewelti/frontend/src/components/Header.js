import React from 'react';

const Header = () => {
  return (
    <header>
      <div className="container">
        <div className="row">
          <div className="col-md-6">
            <img src="/path/to/your/logo.png" alt="Jewelti Logo" />
          </div>
          <div className="col-md-6 text-right">
            <button className="btn btn-primary">Sign In</button>
            <button className="btn btn-secondary ml-2">Sign Up</button>
          </div>
        </div>
      </div>
    </header>
  );
};

export default Header;
