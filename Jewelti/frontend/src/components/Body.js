import React from 'react';

const Body = () => {
  return (
    <section className="py-5">
      <div className="container">
        <div className="row">
          <div className="col-md-6">
            <h2>Welcome to Jewelti NFT Certification</h2>
            <p>Unlock the power of NFTs for your jewelry items.</p>
            <button className="btn btn-primary">Learn More</button>
          </div>
          <div className="col-md-6">
            <img src="/path/to/your/jewelry-image.png" alt="Jewelry" />
          </div>
        </div>
      </div>
    </section>
  );
};

export default Body;
