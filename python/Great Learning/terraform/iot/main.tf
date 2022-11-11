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