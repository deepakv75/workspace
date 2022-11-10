

resource "aws_iot_certificate" "iot_certificate" {
  active = true
  provisioner "local-exec" {
    command = "wget https://www.amazontrust.com/repository/AmazonRootCA1.pem"
  }
}

