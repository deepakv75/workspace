resource "aws_iot_thing_type" "iot-thing-type" {
  name = "iot-thing-type"
}

output "iot-thing-type-arn" {
  description = "iot-thing-type-arn"
  value       = aws_iot_thing_type.iot-thing-type.arn

}
