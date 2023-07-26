const express = require('express');
const app = express();

// Custom error handler for 404 (Not Found) errors
app.use((req, res, next) => {
  const error = new Error('Not Found');
  error.status = 401;
  next(error);
});

// Custom error handler for 401 (Unauthorized) errors
app.use((error, req, res, next) => {
  if (error.status === 401) {
    res.status(401).json({
      error: {
        message: 'Unauthorized'
      }
    });
  } else {
    next(error);
  }
});

// Custom error handler for 403 (Forbidden) errors
app.use((error, req, res, next) => {
  if (error.status === 403) {
    res.status(403).json({
      error: {
        message: 'Forbidden'
      }
    });
  } else {
    next(error);
  }
});

// Custom error handler for all other errors
app.use((error, req, res, next) => {
  res.status(error.status || 500);
  res.json({
    error: {
      message: error.message
    }
  });
});

// Start the server
app.listen(3000, () => {
  console.log('Server started on port 3000');
});