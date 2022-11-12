resource "aws_iam_role" "iot-rule-role" {
  name = "iot-rule-role"
  description = "Creating role for iot-rule"
  assume_role_policy = jsonencode({
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "Service": "iot.amazonaws.com"
            },
            "Action": "sts:AssumeRole"
        }
        ]
    })
    managed_policy_arns = [
      aws_iam_policy.iam-rule-role-custom-policy.arn
    ]
    depends_on = [
      aws_dynamodb_table.iot-raw-data,
      aws_iam_policy.iam-rule-role-custom-policy
    ]
}

resource "aws_iam_policy" "iam-rule-role-custom-policy" {
  name = "iam-rule-role-custom-policy"

  policy = jsonencode({
    "Version": "2012-10-17",
    "Statement": [
      {
          "Effect": "Allow",
          "Action": "dynamodb:PutItem",
          "Resource": "${aws_dynamodb_table.iot-raw-data.arn}"
      }
    ]
  })
 }

resource "aws_iot_topic_rule" "iot-topic-rule" {
  name        = "iotTopicRule"
  description = "iot rule for putting data in dynamodb"
  enabled     = true
  sql         = "SELECT * FROM '${var.iot-topic}'"
  sql_version = "2016-03-23"

  dynamodbv2 {
    put_item {
      table_name = aws_dynamodb_table.iot-raw-data.name
    }
    role_arn = aws_iam_role.iot-rule-role.arn
  }
}

output "iot-rule-role-arn" {
  description = "iot-rule-role-arn"
  value       = aws_iot_topic_rule.iot-topic-rule.arn
}

output "iam-rule-role-custom-policy-arn" {
  description = "iam-rule-role-policy-arn"
  value       = aws_iam_policy.iam-rule-role-custom-policy.id
}

output "iot-topic-rule-arn" {
  description = "iot-topic-rule-arn"
  value       = aws_iot_topic_rule.iot-topic-rule.arn
}