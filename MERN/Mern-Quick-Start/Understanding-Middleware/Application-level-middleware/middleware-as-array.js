const express = require('express')
const app = express()

/*  Middleware can also be declared in an array for reusability.

	This example shows an array with a middleware sub-stack that
 	handles GET requests to the /user/:id path
*/   
function logOriginalUrl(req, res, next) {
	console.log('Request URL:', req.originalUrl)
	next()
}

function logMethod(req, res, next) {
	console.log('Request Type:', req.method)
	next()
}

const logStuff = [logOriginalUrl, logMethod]

app.get('/user/:id', logStuff, (req, res, next) => {
	res.send('User Info')
})
  

// handler for the /user/:id path, which prints the user ID
app.get('/user/:id', (req, res, next) => {
	res.send(req.params.id)
})

app.listen(
	1337,
	() => console.log('Web Server running on port 1337'),
)