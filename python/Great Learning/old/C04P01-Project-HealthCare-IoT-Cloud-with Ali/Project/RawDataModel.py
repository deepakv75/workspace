from os import device_encoding
from urllib import response
import boto3
from boto3.dynamodb.conditions import Key, Attr
from Database import Database


class RawDataModel:

    def __init__(self):
        self._db = Database('bsm_data')

    def find_all(self):
        response=self._db.scan_data()
        return response

    def find(self, deviceid, sensortype, startdate, enddate):
        ke=Key('deviceid').eq(deviceid) & Key('timestamp').between(startdate,enddate)
        fe=Attr('datatype').eq(sensortype)
        response = self._db.query_data(ke,fe)
        return response