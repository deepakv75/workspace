import boto3
#from decimal import decimal
import json

dynamodb = boto3.resource('dynamodb')
table=dynamodb.Table('BSM_DATA')
print("Load data to BSM_DATA")
raw_records = [json.loads(line)
        for line in open('BSM_RAW_DATA.json', 'r', encoding='utf-8')]
for items in raw_records:
    table.put_item(Item=items)
print("records are loaded")



