import React from 'react';
import { Container, Row, Col, Button } from 'react-bootstrap';

const Body = () => {
  return (
    <section className="py-5">
      <Container>
        <Row>
          <Col md={6} className="text-center text-md-left">
            <h2>Welcome to Jewelti NFT Certification</h2>
            <p className="lead">
              Unlock the power of NFTs for your jewelry items.
            </p>
            <Button variant="primary">Learn More</Button>
          </Col>
          <Col md={6} className="mt-4 mt-md-0 text-center">
            <img
              src="/path/to/your/jewelry-image.png"
              alt="Jewelry"
              className="img-fluid"
            />
          </Col>
        </Row>
      </Container>
    </section>
  );
};

export default Body;
