resource "aws_iot_policy" "iot-thing-policy" {
  name = "iot-thing-policy"

  # Terraform's "jsonencode" function converts a
  # Terraform expression result to valid JSON syntax.
  policy = jsonencode({
    "Version": "2012-10-17",
    "Statement": [
      {
        "Effect": "Allow",
        "Action": "*",
        "Resource": "*"
      }
  ]
})
}

output "iot-thing-policy-arn" {
  description = "iot-thing-policy-arn"
  value       = aws_iot_policy.iot-thing-policy.arn
}