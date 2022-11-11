resource "aws_iot_certificate" "iot-device-1-certificate" {
  depends_on = [
    null_resource.folder_cert
  ]
  active = true
  provisioner "local-exec" {
    command = <<EOT
      mkdir ${path.module}/cert/${var.iot-device-1}
      cd ${path.module}/cert/${var.iot-device-1}
      wget https://www.amazontrust.com/repository/AmazonRootCA1.pem
    EOT
  }
}

resource "aws_iot_policy_attachment" "iot-device-1-certificate-policy-attachment" {
  policy = aws_iot_policy.iot-device-policy.name
  target = aws_iot_certificate.iot-device-1-certificate.arn
  depends_on = [
    aws_iot_certificate.iot-device-1-certificate,
    aws_iot_policy.iot-device-policy
  ]
}

resource "local_file" "iot-device-1-certificate-pem" {
    content  = aws_iot_certificate.iot-device-1-certificate.certificate_pem
    filename = "cert/${var.iot-device-1}/certificate.pem.crt"
}

resource "local_file" "iot-device-1-certificate-private-key-pem" {
    content  = aws_iot_certificate.iot-device-1-certificate.private_key
    filename = "cert/${var.iot-device-1}/private.pem.key"
}

resource "local_file" "iot-device-1-certificate-public-key-pem" {
    content  = aws_iot_certificate.iot-device-1-certificate.public_key
    filename = "cert/${var.iot-device-1}/public.pem.key"
}

