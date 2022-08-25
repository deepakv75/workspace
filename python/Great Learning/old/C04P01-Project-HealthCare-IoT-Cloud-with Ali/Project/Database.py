# Imports boto3
from queue import Empty
import boto3
from boto3.dynamodb.conditions import Key

class Database:
   
    def __init__(self, collection):
        self._dynamodb = boto3.resource('dynamodb')
        self._db_collection = self._dynamodb.Table(collection)

    
    def get_single_data(self, data):
        document = self._db_collection.get_item(key = data)
        return document['Item']
    
    def insert_single_data(self, data):
        document = self._db_collection.put_item(Item = data)
        return document

    def insert_all(self, data):
        with self._db_collection.batch_writer() as batch:
            for i in batch:
                batch.put_item(Item=i)
        return batch

    def delete_single_data(self, data):
        document = self._db_collection.delete_item(Item = data)
        return document

    def update_single_data(self, data, updateexp, expresssionattrval) :
        document = self._db_collection.update_item(key = data, UpdateExpression = updateexp, ExpressionAttributeValues = expresssionattrval)
        return document['Item']

    def query_data(self,ke,fe):
        document = self._db_collection.query(KeyConditionExpression = ke, FilterExpression = fe)
        return document['Items']
    
    def scan_data(self):
        document = self._db_collection.scan()
        return document['Items']
    
    