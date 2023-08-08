const crypto = require('crypto');

// Generate a secure session secret with a length of 64 bytes (512 bits)
const generateSessionSecret = () => {
  const secretLength = 64; // 64 bytes = 512 bits
  return crypto.randomBytes(secretLength).toString('base64');
};

const sessionSecret = generateSessionSecret();
console.log('Session Secret:', sessionSecret);