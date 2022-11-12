resource "aws_iot_thing_group" "iot-thing-group" {
  name = "iot-thing-group"
}

resource "aws_iot_thing_group" "iot-thing-subgroup" {
  name = "iot-thing-subgroup"
  parent_group_name = aws_iot_thing_group.iot-thing-group.name
  depends_on = [
    aws_iot_thing_group.iot-thing-group
  ]
}

output "iot-thing-group-arn" {
  description = "iot-thing-group-arn"
  value       = aws_iot_thing_group.iot-thing-group.arn
}

output "iot-thing-subgroup-arn" {
  description = "iot-thing-subgroup-arn"
  value       = aws_iot_thing_group.iot-thing-subgroup.arn
}