provider "aws" {
  region = "us-east-1"
  profile = "carzso"
}

resource "aws_security_group" "ECServerSecurityGroup" {
  name        = "ECServerSecurityGroup"
  description = "Enable SSH"
  vpc_id      = var.VPCId

  ingress {
    description = "SSH from VPC"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name = "ECServerSecurityGroup"
  }
}

resource "aws_key_pair" "ec2-server-key" {
  key_name   = "ec2-server-key"
  public_key = "ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABgQCvdPvPRpLQHeC3GijmRfRGusr9BNyL62sQin8G3er2ay3Mi3yQdn9GAaXImp+S8raRbJ69PcSt/OQd7ZeRp290vIjsFLBfnosyDlbj83EP4Wap+pTr0RBD3aH6/V12AECdqwXdh4M59++O3plhKC+4HjWI3xpy/g3p0eiHIHIQLAG9iADcjp33q6NgMnykli0ygk3sKEYAylvw2FNJ1Q45w6vJ/m2d8dHGRXBvfX2TgVbiVisxfIprYshJogNmqf+jMRouMxG0R3m1xmfqYoGkvdExqLsgrhZTSgMTaa0fwhFWdaCsYtsfOk/gZWZ8ljCZG1faZ4vhB/XqRqz0YHkW+HIvhxud5/BknOaSSHLaZaUAiUCis4C48vSPMiIkiBl69d7IuIe8F0N1sshboHj7wUDZwOXKRGO6yoabRlAR3bhi02TxYUvBaH7pdsuLybfJG7N6f0fmzrpSZnXpCRHhpxk2EHv+Ok+1C/FM2jejAFUovofJYx/AN/LSetYpygk= deepak@Deepaks-MacBook-Air.local"
  tags = {
    Name = "EC2ServerKey"
  }
}

resource "aws_iam_role" "EC2ServerInstanceRole" {
  name = "EC2ServerInstanceRole"
  assume_role_policy = jsonencode({
    "Version" : "2012-10-17",
    "Statement" : [
      {
        "Effect" : "Allow",
        "Principal" : {
          "Service" : [
            "ec2.amazonaws.com"
          ]
        },
        "Action" : [
          "sts:AssumeRole"
        ]
      }
    ]
  })
  managed_policy_arns = [
    "arn:aws:iam::aws:policy/AWSCodeDeployFullAccess",
    "arn:aws:iam::aws:policy/AWSCodePipelineFullAccess",
    "arn:aws:iam::aws:policy/AmazonS3FullAccess",
    "arn:aws:iam::aws:policy/AmazonKinesisFullAccess",
    "arn:aws:iam::aws:policy/AWSCodePipeline_FullAccess"
  ]
  tags = {
    Name = "EC2ServerInstanceRole"
  }
}

resource "aws_iam_instance_profile" "EC2ServerInstanceProfile" {
  name = "EC2ServerInstanceProfile"
  role = aws_iam_role.EC2ServerInstanceRole.name
}

resource "aws_network_interface" "EC2ServerNetworkInterface" {
  subnet_id       = var.SubnetId
  security_groups = [aws_security_group.ECServerSecurityGroup.id]

}

resource "aws_instance" "EC2Server" {
  ami                  = var.InstanceAMI
  instance_type        = var.InstanceType
  key_name             = aws_key_pair.ec2-server-key.key_name
  iam_instance_profile = aws_iam_instance_profile.EC2ServerInstanceProfile.name

  network_interface {
    network_interface_id  = aws_network_interface.EC2ServerNetworkInterface.id
    device_index          = 0
    delete_on_termination = false
  }
  user_data = file("user-data.sh")
  tags = {
    Name = "EC2Server"
  }
}

resource "aws_kinesis_stream" "KinesisStream" {
  name        = "m03p02_raw_data_stream"
  shard_count = 2

  stream_mode_details {
    stream_mode = "PROVISIONED"
  }

  tags = {
    Name = "m03p02_raw_data_stream"
  }
}

resource "aws_sns_topic" "SNSTopic" {
  name         = "m03p02_anomaly_alerts"
  display_name = "m03p02_anomaly_alerts"
  tags = {
    Name = "m03p02_anomaly_alerts"
  }
}

resource "aws_sns_topic_subscription" "SNSTopicSubscription" {
  topic_arn = aws_sns_topic.SNSTopic.arn
  protocol  = "email"
  endpoint  = "deepakv75@gmail.com"
}


resource "aws_dynamodb_table" "DynamoTable" {
  name           = "m03p02_anomaly_data"
  billing_mode   = "PROVISIONED"
  read_capacity  = 5
  write_capacity = 5
  hash_key       = "deviceid"
  range_key      = "timestamp"

  attribute {
    name = "deviceid"
    type = "S"
  }

  attribute {
    name = "timestamp"
    type = "S"
  }

  tags = {
    Name = "m03p02_anomaly_data"
  }
}

resource "aws_s3_bucket" "S3Bucket" {
  bucket = var.S3Bucket
  tags = {
    Name = var.S3Bucket
  }
}

resource "aws_s3_bucket_acl" "S3BucketACL" {
  bucket = aws_s3_bucket.S3Bucket.id
  acl    = "private"
}

resource "aws_s3_bucket_public_access_block" "S3BucketPublicAccess" {
  bucket = aws_s3_bucket.S3Bucket.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_versioning" "S3BucketVersioning" {
  bucket = aws_s3_bucket.S3Bucket.id
  versioning_configuration {
    status = "Suspended"
  }
}

resource "aws_s3_object" "S3BucketObject" {
  bucket = aws_s3_bucket.S3Bucket.id
  key    = var.S3CodeZip
  source = "../src/${var.S3CodeZip}"
  etag   = filemd5("../src/${var.S3CodeZip}")
}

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
    anomaly_table = dynamodb_res.Table('m03p02_anomaly_data')

    sns_client = boto3.client('sns', region_name=AWS_REGION)
    topic_arn = "${aws_sns_topic.SNSTopic.arn}"

    for record in event['Records']:
        data_point = base64.b64decode(record['kinesis']['data'])
        data_point = str(data_point, 'utf-8')
        pprint(data_point, sort_dicts=False)
        data_point = json.loads(data_point)

        anomaly_type = {}

        if data_point["value"] <= (1.1 * float(data_point['lowest_temp'])):
            anomaly_type = "Cold"
        elif data_point["value"] >= (0.9 * float(data_point['highest_point'])):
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
                            Message=str("Anomaly value = " + str(anomaly_data['value']) + " is detected. " + "Detcted temperature can be categorized as " + anomaly_data['anomalyType']) , 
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
  #source_code_hash = filebase64sha256("${data.archive_file.LambdaInline.output_path}")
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
  event_source_arn  = aws_kinesis_stream.KinesisStream.arn
  function_name     = aws_lambda_function.LambdaFunction.arn
  starting_position = "LATEST"
  enabled           = true
}


resource "aws_iam_role" "CodeDeployServiceRole" {
  name = "CodeDeployServiceRole"
  assume_role_policy = jsonencode({
    "Version" : "2012-10-17",
    "Statement" : [
      {
        "Sid" : "",
        "Effect" : "Allow",
        "Principal" : {
          "Service" : "codedeploy.amazonaws.com"
        },
        "Action" : "sts:AssumeRole"
      }
    ]
  })
  managed_policy_arns = [
    "arn:aws:iam::aws:policy/service-role/AWSCodeDeployRole"
  ]
  tags = {
    Name = "CodeDeployServiceRole"
  }
}

resource "aws_codedeploy_app" "CodeDeployApplication" {
  compute_platform = "Server"
  name             = "m03p02-codedeploy-app"
  tags = {
    Name = "CodeDeployApplication"
  }
}

resource "aws_codedeploy_deployment_group" "CodeDeploymentGroup" {
  app_name              = aws_codedeploy_app.CodeDeployApplication.name
  deployment_group_name = "m03p02-codedeploy-group"
  service_role_arn      = aws_iam_role.CodeDeployServiceRole.arn

  ec2_tag_set {
    ec2_tag_filter {
      key   = var.TagKey
      type  = "KEY_AND_VALUE"
      value = var.TagValue
    }
  }
  
}