resource "aws_dynamodb_table" "iot-raw-data" {
    name = "iot-raw-data"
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
    Name = "iot-raw-data"
  }
}

resource "aws_dynamodb_table" "iot-agg-data" {
    name = "iot-agg-data"
    billing_mode   = "PROVISIONED"
  read_capacity  = 5
  write_capacity = 5
  hash_key       = "deviceid_sensortype"
  range_key      = "timestamp"

  attribute {
    name = "deviceid_sensortype"
    type = "S"
  }

  attribute {
    name = "timestamp"
    type = "S"
  }

  tags = {
    Name = "iot-raw-data"
  }
}

resource "aws_dynamodb_table" "iot-alerts-data" {
    name = "iot-alerts-data"
    billing_mode   = "PROVISIONED"
  read_capacity  = 5
  write_capacity = 5
  hash_key       = "deviceid_sensortype_ruletype"
  range_key      = "timestamp"

  attribute {
    name = "deviceid_sensortype_ruletype"
    type = "S"
  }

  attribute {
    name = "timestamp"
    type = "S"
  }

  tags = {
    Name = "iot-alerts-data"
  }
}

resource "aws_appautoscaling_target" "iot-raw-data-read-target" {
    max_capacity       = 10
    min_capacity       = 1
    resource_id        = "table/${aws_dynamodb_table.iot-raw-data.name}"
    scalable_dimension = "dynamodb:table:ReadCapacityUnits"
    service_namespace  = "dynamodb"
}

resource "aws_appautoscaling_policy" "iot-raw-data-read-policy" {
    name               = "dynamodb-read-capacity-utilization-${aws_appautoscaling_target.iot-raw-data-read-target.resource_id}"
    policy_type        = "TargetTrackingScaling"
    resource_id        = "${aws_appautoscaling_target.iot-raw-data-read-target.resource_id}"
    scalable_dimension = "${aws_appautoscaling_target.iot-raw-data-read-target.scalable_dimension}"
    service_namespace  = "${aws_appautoscaling_target.iot-raw-data-read-target.service_namespace}"

    target_tracking_scaling_policy_configuration {
        predefined_metric_specification {
            predefined_metric_type = "DynamoDBReadCapacityUtilization"
        }
        target_value = 70
    }
}

resource "aws_appautoscaling_target" "iot-raw-data-write-target" {
    max_capacity       = 10
    min_capacity       = 1
    resource_id        = "table/${aws_dynamodb_table.iot-raw-data.name}"
    scalable_dimension = "dynamodb:table:WriteCapacityUnits"
    service_namespace  = "dynamodb"
}

resource "aws_appautoscaling_policy" "iot-raw-data-write-policy" {
    name               = "dynamodb-write-capacity-utilization-${aws_appautoscaling_target.iot-raw-data-write-target.resource_id}"
    policy_type        = "TargetTrackingScaling"
    resource_id        = "${aws_appautoscaling_target.iot-raw-data-write-target.resource_id}"
    scalable_dimension = "${aws_appautoscaling_target.iot-raw-data-write-target.scalable_dimension}"
    service_namespace  = "${aws_appautoscaling_target.iot-raw-data-write-target.service_namespace}"

    target_tracking_scaling_policy_configuration {
        predefined_metric_specification {
            predefined_metric_type = "DynamoDBWriteCapacityUtilization"
        }
        target_value = 70
    }
}

output "iot-raw-data-arn" {
  description = "iot-raw-data-arn"
  value = aws_dynamodb_table.iot-raw-data.arn
}

output "iot-agg-data-arn" {
  description = "iot-agg-data-arn"
  value = aws_dynamodb_table.iot-agg-data.arn
}

output "iot-alerts-data-arn" {
  description = "iot-alerts-data-arn"
  value = aws_dynamodb_table.iot-alerts-data.arn
}