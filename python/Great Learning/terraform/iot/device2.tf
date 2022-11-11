resource "aws_iot_certificate" "iot_certificate_device_2" {
  depends_on = [
    null_resource.folder_cert
  ]
  active = true
  provisioner "local-exec" {
    command = <<EOT
      mkdir ${path.module}/cert/${var.device2}
      cd ${path.module}/cert/${var.device2}
      wget https://www.amazontrust.com/repository/AmazonRootCA1.pem
    EOT
  }
}

resource "local_file" "certificate_device_2_pem" {
    content  = aws_iot_certificate.iot_certificate_device_2.certificate_pem
    filename = "cert/${var.device2}/certificate.pem.crt"
}

resource "local_file" "private_device_2_pem" {
    content  = aws_iot_certificate.iot_certificate_device_2.private_key
    filename = "cert/${var.device2}/private.pem.key"
}

resource "local_file" "public_device_2_pem" {
    content  = aws_iot_certificate.iot_certificate_device_2.public_key
    filename = "cert/${var.device2}/public.pem.key"
}
