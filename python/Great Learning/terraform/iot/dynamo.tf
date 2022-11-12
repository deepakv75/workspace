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