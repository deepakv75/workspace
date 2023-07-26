const crypto = require('crypto');

// Function to generate a hashed password
function generateHashedPassword(password) {
    const hash = crypto.createHash('sha256').update(password);
    hash.update('123456');
    console.log(hash.digest('hex'));
}



// Function to authenticate user
function authenticateUser (password) {
    const hash = crypto.createHash('sha256').update(password);
    hash.update('123456');
    console.log(hash.digest('hex'));
}

// Simulated user database (In a real application, this would be stored in a database)
const users = [];

// Usage example
const username = 'john_doe';
const password = 'mySecurePassword';

generateHashedPassword(password);

const loginUsername = 'john_doe';
const loginPassword = 'mySecurePassword';

authenticateUser(loginPassword);