# Imports boto3
import boto3
# Imports boto3 exceptions class
from botocore.exceptions import ClientError

# Database class is used for interacting with DynamoDB. All the model files will be using an object of Database
# class to perform various CRUD operations, query and scan the DynamoDB tables
class Database:
   
    def __init__(self, collection):
        boto3.setup_default_session(profile_name='carzso')
        self._dynamodb = boto3.resource('dynamodb')
        self._db_collection = self._dynamodb.Table(collection)

    # This function is use to get single item from DynamoDB tables based on Key parameters
    def get_single_data(self, data):
        try:
            document = self._db_collection.get_item(Key = data)
        except ClientError as e:
            print(e.response['Error']['Message'])
        else:
            return document['Item']
    
    # This function is use to put single item in DynamoDB tables
    def insert_single_data(self, data):
        try:
            self._db_collection.put_item(Item = data)
        except ClientError as e:
            print(e.response['Error']['Message'])
            return False
        else:
            return True

    # This function is use to put items in tables through DynamoDB batch
    def insert_all(self, data, partition_key, sort_key):
        try:
            with self._db_collection.batch_writer(overwrite_by_pkeys=[partition_key, sort_key]) as batch:
                for i in data:
                    batch.put_item(Item=i)
        except ClientError as e:
            print(e.response['Error']['Message'])
            return False
        else:
            return True

    # This function is use to delete single item from DynamoDB table
    def delete_single_data(self, data):
        try:
            self._db_collection.delete_item(Key = data)
        except ClientError as e:
            print(e.response['Error']['Message'])
            return False
        else:
            return True

    # This function is use to update a single item in DynamoDB table
    def update_single_data(self, data, ue, eav) :
        try:
            self._db_collection.update_item(key = data, UpdateExpression = ue, ExpressionAttributeValues = eav)
        except ClientError as e:
            print(e.response['Error']['Message'])
            return False
        else:
            return True

    # This function is use to query DynamoDB tables based on Partition Key values and Filter on a particular 
    # attribute value
    def query_data(self,ke,fe):
        try:
            document = self._db_collection.query(KeyConditionExpression = ke, FilterExpression = fe, ScanIndexForward=True)
        except ClientError as e:
            print(e.response['Error']['Message'])
        else:
            return document['Items']
    
    # This function is to get all the items from DynamoDB table with limiitaion of 1MB
    def scan_data(self, fe):
        try:
            document = self._db_collection.scan()
        except ClientError as e:
            print(e.response['Error']['Message'])
        else:    
            return document['Items']
    
    