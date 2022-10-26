import boto3
import time
import json
import base64
import datetime
from boto3.dynamodb.conditions import Key, Attr
from decimal import Decimal
from botocore.exceptions import ClientError
import logging

# Get the service resource.
stock_list = ["MSFT", "MVIS", "GOOG", "SPOT", "INO", "OCGN", "ABML", "RLLCF", "JNJ", "PSFE"]

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table("POI_Alert_Table")
sns_client = boto3.client('sns', region_name='us-east-1')
logger = logging.getLogger(__name__)

today = datetime.datetime(2022, 9, 15)
yesterday = datetime.datetime(2022, 9, 14)


def lambda_handler(event, context):
    for record in event['Records']:
        # Kinesis data is base64 encoded so decode here
        print("Decode_Payload", record)
        payload = base64.b64decode(record["kinesis"]["data"])
        print("Decoded payload: " + str(payload))
        pay_load = json.loads(payload, parse_float=Decimal)
        print("Payload ", pay_load)
        stock = pay_load['stock_id']
        timestamp = pay_load['TimeStamp']
        poi_high = pay_load['fiftyTwoWeekHigh'] * Decimal(0.8)
        poi_low = pay_load['fiftyTwoWeekLow'] * Decimal(1.2)
        price = pay_load['Close']
        print("Calculate Payload for POI")
        if (pay_load['Close'] >= poi_high) or (pay_load['Close'] <= poi_low):
            print("Inside POI  check")
            data = {
                "stock_id": stock,
                "TimeStamp": timestamp,
                "POI_High": poi_high,
                "POI_Low": poi_low,
                "Price": price,
                "Date": timestamp[:10]
            }
            print("data payload", data["stock_id"], "::", data["TimeStamp"], "::", data["Date"])
            ###Query the table whether it has already an entry for the stock on a particular day
            ke=Key('stock_id').eq(stock)
            fe=Attr('Date').eq(data["Date"])
            query_event=table.query(KeyConditionExpression=ke,FilterExpression=fe)
            print("query_event",query_event)
            if query_event['Count'] >= 1:
                print("Entry found in Dynamo db for stock and skipping sns")
                response = table.put_item(Item=data)
                print("response",response)
                #response = table.tramsact_write_items(Item=data)
                print("Alert is already generated for the day")
            else:
                print("Entry not found in Dynamo db for stock and triggerring sns")
                ###The Alert event will be saved in the stock dictionary
                ###Send the Event alert to SNS
                topic_arn = "arn:aws:sns:us-east-1:622308746505:yfi_poi_alert"
                message = "Alert for:" + data["stock_id"] + " on " + data["TimeStamp"] + "\n on date:" + data["Date"] + "\nfor price:" + str(data["Price"])
                sns_client.publish(TopicArn=topic_arn, Message=message, Subject="POI Alert")
                response = table.put_item(Item=data)
