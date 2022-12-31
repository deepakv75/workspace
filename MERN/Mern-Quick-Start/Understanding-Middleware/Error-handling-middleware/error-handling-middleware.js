const express = require('express')
const app = express()

app.use((err, req, res, next) => {
	console.error(err.stack)
	res.status(500).send('Something broke!')
})

app.listen(
	1337,
	() => console.log('Web Server running on port 1337'),
)