const mongoose = require('mongoose')
const express = require('express')
const session = require('express-session')
const bodyParser = require('body-parser')
// connect-mongo change 1
//const MongoStore = require('connect-mongo')(session)
const MongoStore = require('connect-mongo')
const api = require('./api/controller')
const app = express()

mongoose.set('strictQuery', false);
const db = mongoose.connect(
	'mongodb://localhost:27017/test'
).then(conn => conn).catch(console.error)

app.use(bodyParser.json())

app.use((request, response, next) => {
	Promise.resolve(db).then(
		(connection, err) => (
			typeof connection !== 'undefined'
				? next()
				: next(new Error('MongoError'))
		)
	)
})

/*
    connect-mongo change 2.
    app.use(session({
             secret: 'MERN Cookbook Secrets',
             resave: false,
             saveUninitialized: true,
             store: new MongoStore({
                 collection: 'sessions',
                 mongooseConnection: mongoose.connection,
             }),
}))
*/

app.use(session({
	secret: 'MERN Cookbook Secrets',
	resave: false,
	saveUninitialized: true,
	store: MongoStore.create({
		collection: 'sessions',
		mongoUrl: 'mongodb://localhost:27017/test',
	}),
}))

app.use('/users', api)
app.listen(
	1337,
	() => console.log('Web Server running on port 1337'),
)