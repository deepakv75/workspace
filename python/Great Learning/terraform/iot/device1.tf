resource "aws_iot_certificate" "iot_certificate_device_1" {
  depends_on = [
    null_resource.folder_cert
  ]
  active = true
  provisioner "local-exec" {
    command = <<EOT
      mkdir ${path.module}/cert/${var.device1}
      cd ${path.module}/cert/${var.device1}
      wget https://www.amazontrust.com/repository/AmazonRootCA1.pem
    EOT
  }
}

resource "local_file" "certificate_device_1_pem" {
    content  = aws_iot_certificate.iot_certificate_device_1.certificate_pem
    filename = "cert/${var.device1}/certificate.pem.crt"
}

resource "local_file" "private_device_1_pem" {
    content  = aws_iot_certificate.iot_certificate_device_1.private_key
    filename = "cert/${var.device1}/private.pem.key"
}

resource "local_file" "public_device_1_pem" {
    content  = aws_iot_certificate.iot_certificate_device_1.public_key
    filename = "cert/${var.device1}/public.pem.key"
}

