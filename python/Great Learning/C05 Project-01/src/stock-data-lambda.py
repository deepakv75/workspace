import json
import base64
import boto3
from decimal import Decimal
from boto3.dynamodb.conditions import Key
from botocore.exceptions import ClientError

def lambda_handler(event, context):
    for record in event['Records']:
        # Getting payload of individual stock data
        stock_data = json.loads(base64.b64decode(record['kinesis']['data']))
        
        # Getting price and convert to float
        price = float(stock_data['price'])
        
        # Calcuating High and low POI values
        high_POI = float(stock_data['52WeekHigh']) * 0.8
        low_POI = float(stock_data['52WeekLow']) * 1.2
        
        # Checking the price is POI (Point of Interest)
        if(price >= high_POI or price <= low_POI):
            
            
            # Checking whether the alert alreadyn send to the user for the day for that stock.
            # this is acheived by checking if any record of that stock for that date present then
            # alert is already been sent, so there is no need to send it again.
            
            # Creating dynamodb client
            dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
            
            # Creating dyamodb table object
            stock_pois_table = dynamodb.Table('stock-pois')
            
            # Query dyamodb table for records already exist for the date for that stock
            query = stock_pois_table.query(
                KeyConditionExpression=Key('stockid').eq(stock_data['stockid']) & Key('timestamp').begins_with(stock_data['timestamp'][0:10])
            )
            
            # If no record found that preparing to send SNS message
            if(query['Count']==0):
                
                # Creating SNS client
                sns = boto3.client('sns', region_name='us-east-1')
                
                # Topic ARN for SNS
                topic_arn = "arn:aws:sns:us-east-1:848880885953:stock-data-sns"
                
                # Creating and Formating the Message
                sub = f"Stock POI found for stock : {stock_data['stockid']} at {stock_data['timestamp']}"
               
                msg = f"Hi,"
                msg += f"\n\n"
                msg += f"Current stock price {price} of stock - {stock_data['stockid']} found to be a POI"
                msg += f"(Point of Interest) at {stock_data['timestamp']}\n"
                msg += f"\n"
                if(price >= high_POI):
                    msg += f"The price breached the marker (>=) of 80% of 52 week High Price ({high_POI}) and may be its seems like a best"
                    msg += f" time to sell from the '{stock_data['stockid']}' stock.\n"
                else:
                    msg += f"The price breached the marker (<=) of 120% of 52 week Low Price ({low_POI}) and may be its seems like a best"
                    msg += f" time to buy from the '{stock_data['stockid']}' stock.\n"
                msg += f"\n"
                msg += f"With Best Wishes,\n"
                msg += f"Investment Team"
                msg += f"\n"
                
                # Sending message for POI
                try:
                    sns.publish(TopicArn=topic_arn, Message=msg, Subject=sub)
                except ClientError as e:
                    print(e.response['Error']['Message'])
                    
                # Adding POI's data to stock_pois_table 
            try:
                response=stock_pois_table.put_item(Item=json.loads(json.dumps(stock_data),parse_float=Decimal))
                print(response)
            except ClientError as e:
                print(e.response['Error']['Message'])
                
    return 'Successfully processed {} records.'.format(len(event['Records']))
            
                
                
        
        
    