const express = require('express')
const app = express()

// This example shows a middleware function mounted on the /user/:id 
// path. The function is executed for any type of HTTP request on 
// the /user/:id path.
app.use('/user/:id', (req, res, next) => {
  console.log('Request Type:', req.method)
  next()
})

app.listen(
	1337,
	() => console.log('Web Server running on port 1337'),
)