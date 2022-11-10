resource "aws_cloudwatch_log_group" "LambdaLogGroup" {
  name = "/aws/lambda/${var.LambdaFuncName}"

  tags = {
    Name = "${var.LambdaFuncName}-log-group"
  }
}

resource "aws_iam_policy" "LambdaExecutionManagedPolicy" {
  name = "AWSLambdaBasicExecutionRole-custom-policy"

  policy = jsonencode({
    "Version" : "2012-10-17",
    "Statement" : [
      {
        "Effect" : "Allow",
        "Action" : "logs:CreateLogGroup",
        "Resource" : "arn:aws:logs:us-east-1:848880885953:*"
      },
      {
        "Effect" : "Allow",
        "Action" : [
          "logs:CreateLogStream",
          "logs:PutLogEvents"
        ],
        "Resource" : [
          "arn:aws:logs:us-east-1:848880885953:log-group:/aws/lambda/${var.LambdaFuncName}:*"
        ]
      }
    ]
  })
  tags = {
    Name = "LambdaExecutionManagedPolicy"
  }
}

resource "aws_iam_role" "LambdaExecutionRole" {
  name = "LambdaExecutionRole"
  assume_role_policy = jsonencode({
    "Version" : "2012-10-17",
    "Statement" : [
      {
        "Effect" : "Allow",
        "Principal" : {
          "Service" : [
            "lambda.amazonaws.com"
          ]
        },
        "Action" : [
          "sts:AssumeRole"
        ]
      }
    ]
  })
  managed_policy_arns = [
    "arn:aws:iam::aws:policy/AmazonDynamoDBFullAccess",
    "arn:aws:iam::aws:policy/AmazonSNSFullAccess",
    "arn:aws:iam::aws:policy/AmazonKinesisFullAccess",
    "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole",
    aws_iam_policy.LambdaExecutionManagedPolicy.arn
  ]
  tags = {
    Name = "LambdaExecutionRole"
  }
}

data "archive_file" "LambdaInline" {
  type        = "zip"
  output_path = "../src/lambda_func.zip"
  source {
    content  = <<EOF
from pprint import pprint
import boto3
import json
import csv
import datetime
import os
import random
import base64
from decimal import Decimal
from botocore.exceptions import ClientError

def lambda_handler(event, context):
    
    AWS_REGION = 'us-east-1'
    #print(event)
    
    dynamodb_res = boto3.resource('dynamodb', region_name=AWS_REGION)
    anomaly_table = dynamodb_res.Table('dynamo-demo-data')

    sns_client = boto3.client('sns', region_name=AWS_REGION)
    topic_arn = "${aws_sns_topic.snstopic.arn}"

    for record in event['Records']:
        data_point = base64.b64decode(record['kinesis']['data'])
        data_point = str(data_point, 'utf-8')
        pprint(data_point, sort_dicts=False)
        data_point = json.loads(data_point)

        anomaly_type = {}

        if data_point["value"] <= (1.1 * float(data_point['lowest_temp'])):
            anomaly_type = "Cold"
        elif data_point["value"] >= (0.9 * float(data_point['highest_temp'])):
            anomaly_type = "Hot"

        anomaly_data = {'deviceid': data_point["deviceid"], 
                            'anomalyDate': data_point["date"], 
                            'timestamp': data_point["timestamp"], 
                            'value': data_point["value"],
                            'anomalyType': anomaly_type}
        
        anomaly_data = json.loads(json.dumps(anomaly_data), parse_float=Decimal)
        response = anomaly_table.put_item(Item=anomaly_data)
        #pprint("DB Response Data: ", response)
        sns_client.publish(TopicArn=topic_arn, 
                            Message=str("Anomaly value = " + str(anomaly_data['value']) + " is detected. " + "Detected temperature can be categorized as " + anomaly_data['anomalyType']) , 
                            Subject=str(anomaly_data['anomalyType'] + " temperature is detected.")
                            )
    return 1
EOF
    filename = "index.py"
  }
}

resource "aws_lambda_function" "LambdaFunction" {

  # If the file is not in the current working directory you will need to include a
  # path.module in the filename.
  filename         = data.archive_file.LambdaInline.output_path
  function_name    = var.LambdaFuncName
  role             = aws_iam_role.LambdaExecutionRole.arn
  handler          = "index.lambda_handler"
  source_code_hash = data.archive_file.LambdaInline.output_base64sha256
  runtime          = "python3.9"
  timeout          = "60"
  memory_size      = "512"
  tags = {
    Name = "LambdaFunction"
  }
  description = "This lambda function is for detecting anomalies"
  depends_on = [
    data.archive_file.LambdaInline
  ]
}

resource "aws_lambda_event_source_mapping" "LambdaKinesisTrigger" {
  event_source_arn  = aws_kinesis_stream.kinesisStream.arn
  function_name     = aws_lambda_function.LambdaFunction.arn
  starting_position = "LATEST"
  enabled           = true
}


