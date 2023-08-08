const express = require('express');
const mongoose = require('mongoose');
const session = require('express-session');
const authRoutes = require('./routes/auth');
require('dotenv').config();

const app = express();
const port = process.env.PORT || 3000;

mongoose.connect('mongodb://localhost:27017/jewelti', {
  useNewUrlParser: true,
  useUnifiedTopology: true,
});

app.set('view engine', 'ejs'); // Set EJS as the view engine

app.use(express.urlencoded({ extended: true }));

// Update session middleware with the 'secret' option
app.use(
  session({
    secret: process.env.SESSION_SECRET,
    resave: false,
    saveUninitialized: true,
  })
);

app.use('/', authRoutes);

app.listen(port, () => {
  console.log(`Server is running on port ${port}`);
});
