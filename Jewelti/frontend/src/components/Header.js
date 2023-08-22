import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import { Modal, Button } from 'react-bootstrap';

const Header = () => {
  const [showSignInModal, setShowSignInModal] = useState(false);
  const [showSignUpModal, setShowSignUpModal] = useState(false);

  const handleCloseSignInModal = () => setShowSignInModal(false);
  const handleCloseSignUpModal = () => setShowSignUpModal(false);

  const handleShowSignInModal = () => setShowSignInModal(true);
  const handleShowSignUpModal = () => setShowSignUpModal(true);

  return (
    <nav className="navbar navbar-expand-lg navbar-light bg-light">
      <div className="container">
        <Link className="navbar-brand" to="/">
          <img src="/path/to/your/logo.png" alt="Jewelti Logo" />
        </Link>
        <div className="collapse navbar-collapse" id="navbarNav">
          <ul className="navbar-nav ml-auto">
            <li className="nav-item">
              <Button variant="link" onClick={handleShowSignInModal}>
                Sign In
              </Button>
            </li>
            <li className="nav-item">
              <Button variant="link" onClick={handleShowSignUpModal}>
                Sign Up
              </Button>
            </li>
          </ul>
        </div>
      </div>

      {/* Sign In Modal */}
      <Modal show={showSignInModal} onHide={handleCloseSignInModal}>
        <Modal.Header closeButton>
          <Modal.Title>Sign In</Modal.Title>
        </Modal.Header>
        <Modal.Body>
          {/* Add your sign in form here */}
        </Modal.Body>
        <Modal.Footer>
          <Button variant="secondary" onClick={handleCloseSignInModal}>
            Close
          </Button>
          <Button variant="primary">Sign In</Button>
        </Modal.Footer>
      </Modal>

      {/* Sign Up Modal */}
      <Modal show={showSignUpModal} onHide={handleCloseSignUpModal}>
        <Modal.Header closeButton>
          <Modal.Title>Sign Up</Modal.Title>
        </Modal.Header>
        <Modal.Body>
          {/* Add your sign up form here */}
        </Modal.Body>
        <Modal.Footer>
          <Button variant="secondary" onClick={handleCloseSignUpModal}>
            Close
          </Button>
          <Button variant="primary">Sign Up</Button>
        </Modal.Footer>
      </Modal>
    </nav>
  );
};

export default Header;
