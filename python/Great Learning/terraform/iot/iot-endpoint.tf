data "aws_iot_endpoint" "aws-account" {
    depends_on = [
        aws_iot_thing.iot-thing-1,
        aws_iot_thing.iot-thing-2
    ]
}

output "iot-thing-endpoint" {
  description = "iot-thing-endpoint"
  value = data.aws_iot_endpoint.aws-account.endpoint_address
}

