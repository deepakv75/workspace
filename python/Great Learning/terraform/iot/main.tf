provider "aws" {
  profile = "carzso"
}

resource "null_resource" "folder_cert" {
  provisioner "local-exec" {
    command = "mkdir ${path.module}/cert"
    
  }
  provisioner "local-exec" {
    when    = destroy
    command = "rm -rf ${path.module}/cert"
  }
  
}

resource "aws_iot_thing_type" "iot-thing-type" {
  name = "iot-thing-type"
}

resource "aws_iot_thing_group" "iot-thing-group" {
  name = "iot-thing-group"
}

resource "aws_iot_thing_group" "iot-thing-subgroup" {
  name = "iot-thing-subgroup"
  parent_group_name = aws_iot_thing_group.iot-thing-group.name
}


resource "aws_iot_policy" "iot-device-policy" {
  name = "iot-device-policy"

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

data "aws_iot_endpoint" "aws-account" {}