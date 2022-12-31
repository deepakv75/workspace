const express = require('express')
const app = express()

// This example shows a route and its handler function 
// (middleware system). The function handles GET requests to 
// the /user/:id path.
app.get('/user/:id', (req, res, next) => {
  res.send('USER')
})

app.listen(
	1337,
	() => console.log('Web Server running on port 1337'),
)