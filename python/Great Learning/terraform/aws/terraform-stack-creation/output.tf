output "ECServerSecurityGroup" {
  description = "EC2 security group"
  value = aws_security_group.ECServerSecurityGroup.arn
}

output "EC2KeyPairID" {
  description = "EC2 Key Pair"
  value = aws_key_pair.ec2-server-key-pair.id
}

output "EC2InstancePublicIP" {
  description = "The Instance Public IP"
  value       = aws_instance.EC2Server.public_ip
}

output "KinesisArn" {
  description = "Kinesis Data Stream ARN"
  value = aws_kinesis_stream.kinesisStream.arn
}

output "SNSArn" {
  description="SNS ARn Topic"
  value = aws_sns_topic.snstopic.arn
}

output "S3BucketArn" {
  description = "S3 Bucket Arn"
  value       = aws_s3_bucket.S3Bucket.arn
}

output "S3BucketObjectArn" {
  description = "S3 Bucket Object Arn"
  value       = "s3://${aws_s3_bucket.S3Bucket.bucket}/${aws_s3_object.S3BucketObject.id}"
}

output "DynamoDBArn" {
  description = "DynamoDB Arn"
  value       = aws_dynamodb_table.DynamoTable.arn
}

output "LambdaLogGroup" {
  description = "Lambda Log Group Arn"
  value       = aws_cloudwatch_log_group.LambdaLogGroup.arn
}

output "LambdaExecutionRole" {
  description = "Lambda Execution Role Arn"
  value       = aws_iam_role.LambdaExecutionRole.arn
}

output "LambdaFunctionZip" {
  description = "Lambda Function Zip Local Path"
  value       = data.archive_file.LambdaInline.output_path
}

output "LambdaFunction" {
  description = "Lambda Function Arn"
  value       = aws_lambda_function.LambdaFunction.arn
}

output "LambdaKinesisTrigger" {
  description = "LambdaKinesisTrigger ID"
  value       = aws_lambda_event_source_mapping.LambdaKinesisTrigger.id
}
output "CodeDeployServiceRole" {
  description = "CodeDeployServiceRole Arn"
  value       = aws_iam_role.CodeDeployServiceRole.arn
}

output "CodeDeployApp" {
  description = "CodeDeployApp Arn"
  value       = aws_codedeploy_app.CodeDeployApplication.arn
}

output "CodeDeployGroup" {
  description = "CodeDeployGroup Arn"
  value       = aws_codedeploy_deployment_group.CodeDeploymentGroup.arn
}