import boto3
from boto3.dynamodb.conditions import Key
from Database import Database

class AlertDataModel:

    def __init__(self):
        self._db = Database('anomaly_datas')