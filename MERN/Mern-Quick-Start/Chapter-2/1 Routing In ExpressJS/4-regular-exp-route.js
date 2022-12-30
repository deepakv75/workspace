const express = require('express')
const app = express()

app.get(/([a-z]+)-([0-9]+)$/, (request, response, nextHandler) => {
    response.send(request.params)
})
// Output: {"0":"abc","1":"12345"} for path /abc-12345

app.get('/:0-:1', (request, response, nextHandler) => {
    response.send(request.params)
})
// Outputs: {"0":"abc","1":"12345"} for /abc-12345

app.get('/:id-:tag', (request, response, nextHandler) => {
    response.send(request.params)
})
// Outputs: {"id":"abc","tag":"12345"} for /abc-12345

app.get('/:userId/:action-:where', (request, response, nextHandler) => {
    response.send(request.params)
})
// Route path: /123/edit-profile
// Outputs: {"userId":"123","action":"edit","where":"profile"}


app.listen(
	1337,
	() => console.log('Web Server running on port 1337'),
)