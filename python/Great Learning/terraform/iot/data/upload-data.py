import sys
import csv
import boto3
import os
import json
from decimal import Decimal

boto3.setup_default_session(profile_name='carzso')
dynamodb = boto3.resource('dynamodb')

tableName = 'iot-raw-data'
filename = os.path.dirname(os.path.abspath(__file__))+'/'+'iot-raw-data-short.csv'

def main():
    csvfile = open(filename)
    write_to_dynamo(csv.DictReader(csvfile))
    return print("Done")

def write_to_dynamo(rows):
    table = dynamodb.Table(tableName)
    with table.batch_writer() as batch:
        for row in rows:
            data={
                    'deviceid': row['deviceid'],
                    'timestamp': row['timestamp'],
                    'datatype': row['datatype'],
                    'value': float(row['value'])
                }
            batch.put_item(Item=json.loads(json.dumps(data),parse_float=Decimal))

main()
