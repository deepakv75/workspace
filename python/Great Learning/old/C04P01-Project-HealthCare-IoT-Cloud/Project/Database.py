# Imports boto3,
import boto3
from botocore.exceptions import ClientError
from boto3.dynamodb.conditions import Key, Attr

class Database:
   
    def __init__(self, collection):
        self._dynamodb = boto3.resource('dynamodb')
        self._db_collection = self._dynamodb.Table(collection)

    def get_single_data(self, data):
        try:
            document = self._db_collection.get_item(Key = data)
        except ClientError as e:
            print(e.response['Error']['Message'])
        else:
            return document['Item']
    
    def insert_single_data(self, data):
        try:
            document = self._db_collection.put_item(Item = data)
        except ClientError as e:
            print(e.response['Error']['Message'])
        else:
            return document

    def insert_all(self, data, partition_key, sort_key):
        try:
            with self._db_collection.batch_writer(overwrite_by_pkeys=[partition_key, sort_key]) as batch:
                for i in data:
                    batch.put_item(Item=i)
        except ClientError as e:
            print(e.response['Error']['Message'])
        else:
            return batch

    def delete_single_data(self, data):
        document = self._db_collection.delete_item(Key = data)
        return document

    def update_single_data(self, data, updateexp, expresssionattrval) :
        try:
            document = self._db_collection.update_item(key = data, UpdateExpression = updateexp, ExpressionAttributeValues = expresssionattrval)
        except ClientError as e:
            print(e.response['Error']['Message'])
        else:
            return document['Item']

    def query_data(self,ke,fe):
        try:
            document = self._db_collection.query(KeyConditionExpression = ke, FilterExpression = fe, ScanIndexForward=True)
        except ClientError as e:
            print(e.response['Error']['Message'])
        else:
            return document['Items']
    
    def scan_data(self, fe):
        try:
            document = self._db_collection.scan()
        except ClientError as e:
            print(e.response['Error']['Message'])
        else:    
            return document['Items']
    
    