import boto3
from boto3.dynamodb.conditions import Key
from Database import Database

class AggregateModel:

    def __init__(self):
        self._db = Database('aggregated_data')