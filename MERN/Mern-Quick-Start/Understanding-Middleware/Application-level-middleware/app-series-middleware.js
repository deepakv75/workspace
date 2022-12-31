const express = require('express')
const app = express()

/* Here is an example of loading a series of middleware 
   functions at a mount point, with a mount path. It 
   illustrates a middleware sub-stack that prints request 
   info for any type of HTTP request to the /user/:id path.
*/   
app.use('/user/:id', (req, res, next) => {
	console.log('Request URL:', req.originalUrl)
	next()
  }, (req, res, next) => {
	console.log('Request Type:', req.method)
	next()
  })

app.listen(
	1337,
	() => console.log('Web Server running on port 1337'),
)