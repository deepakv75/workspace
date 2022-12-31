const express = require('express')
const app = express()

//This middleware will apply to all the request for the app
//This example shows a middleware function with no mount path
app.use((req, res, next) => {
  console.log('Time:', Date.now())
  next()
})


app.listen(
	1337,
	() => console.log('Web Server running on port 1337'),
)