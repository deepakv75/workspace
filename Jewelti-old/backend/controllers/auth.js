const User = require('../models/User');

exports.getLogin = (req, res) => {
  res.render('login');
};

exports.postLogin = async (req, res) => {
  const { email, password } = req.body;
  const user = await User.findOne({ email });

  if (!user || user.password !== password) {
    return res.redirect('/login');
  }

  req.session.user = user;
  res.redirect('/dashboard');
};

exports.getDashboard = (req, res) => {
  if (!req.session.user) {
    return res.redirect('/login');
  }
  res.render('dashboard', { user: req.session.user });
};

exports.getLogout = (req, res) => {
  req.session.destroy();
  res.redirect('/login');
};
