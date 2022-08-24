from urllib import response
import boto3
from botocore.exceptions import ClientError
from boto3.dynamodb.conditions import Key, Attr
import datetime


db = boto3.resource('dynamodb')
table = db.Table("try")

print(table.scan()['Items'])

res=table.put_item(

    Item={
            'deviceid': 'BSM_G102',
            'timestamp' : '2021-05-29 18:00:01',
            'datatype' : 'HeartRate',
            'value' : 34
        },
)

print(response)
print(datetime.datetime.now())