import { MongoClient } from 'mongodb';
const uri="mongodb+srv://employee:KQv74hu6vx5CaN1g@tut.mwty5qv.mongodb.net/?retryWrites=true&w=majority"
// Enable command monitoring for debugging
const client = new MongoClient(uri, { monitorCommands: true });

client.on('commandStarted', started => console.log(started));
client.db().collection('pets');
await client.insertOne({ name: 'spot', kind: 'dog' });