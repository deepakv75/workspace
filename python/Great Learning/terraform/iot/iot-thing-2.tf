resource "aws_iot_thing" "iot-thing-2" {
  name = var.iot-thing-2
  thing_type_name = aws_iot_thing_type.iot-thing-type.name
  depends_on = [
    aws_iot_thing_type.iot-thing-type
  ]
}

resource "aws_iot_thing_group_membership" "iot-thing-2-group" {
  thing_name       = aws_iot_thing.iot-thing-2.name
  thing_group_name = aws_iot_thing_group.iot-thing-subgroup.name
  depends_on = [
    aws_iot_thing.iot-thing-2,
    aws_iot_thing_group.iot-thing-group
  ]
}

resource "aws_iot_certificate" "iot-thing-2-certificate" {
  active = true
  provisioner "local-exec" {
    command = <<EOT
      mkdir ${path.module}/cert/${var.iot-thing-2}
      cd ${path.module}/cert/${var.iot-thing-2}
      wget https://www.amazontrust.com/repository/AmazonRootCA1.pem
    EOT
  }
  /*depends_on = [
    null_resource.folder_cert
  ]*/
}

resource "local_file" "iot-thing-2-certificate-pem" {
    content  = aws_iot_certificate.iot-thing-2-certificate.certificate_pem
    filename = "cert/${var.iot-thing-2}/certificate.pem.crt"
    depends_on = [
      aws_iot_certificate.iot-thing-2-certificate
    ]
}

resource "local_file" "iot-thing-2-certificate-private-key-pem" {
    content  = aws_iot_certificate.iot-thing-2-certificate.private_key
    filename = "cert/${var.iot-thing-2}/private.pem.key"
    depends_on = [
      aws_iot_certificate.iot-thing-2-certificate
    ]
}

resource "local_file" "iot-thing-2-certificate-public-key-pem" {
    content  = aws_iot_certificate.iot-thing-2-certificate.public_key
    filename = "cert/${var.iot-thing-2}/public.pem.key"
    depends_on = [
      aws_iot_certificate.iot-thing-2-certificate
    ]
}

resource "aws_iot_thing_principal_attachment" "iot-thing-2-certificate-attachment" {
  principal = aws_iot_certificate.iot-thing-2-certificate.arn
  thing     = aws_iot_thing.iot-thing-2.name
  depends_on = [
    aws_iot_thing.iot-thing-2,
    aws_iot_certificate.iot-thing-2-certificate
  ]
  
}

resource "aws_iot_policy_attachment" "iot-thing-2-certificate-policy-attachment" {
  policy = aws_iot_policy.iot-thing-policy.name
  target = aws_iot_certificate.iot-thing-2-certificate.arn
  depends_on = [
    aws_iot_certificate.iot-thing-2-certificate,
    aws_iot_policy.iot-thing-policy
  ]
}

output "iot-thing-2" {
  description = "iot-thing-2-arn"
  value       = aws_iot_thing.iot-thing-2.arn
}

output "iot-thing-2-type-name" {
  description = "iot-thing-2-type-name"
  value       = aws_iot_thing.iot-thing-2.thing_type_name
}

output "iot-thing-2-group-name" {
  description = "iot-thing-2-arn"
  value       = aws_iot_thing_group_membership.iot-thing-2-group.thing_group_name
}

output "iot-thing-2-certificate-arn" {
  description = "iot-thing-2-certificatearn"
  value       = aws_iot_certificate.iot-thing-2-certificate.arn

}

output "iot-thing-2-certificate-pem" {
  description = "iot-thing-2-certificate-pem"
  value       = aws_iot_certificate.iot-thing-2-certificate.certificate_pem
  sensitive = true
}

output "iot-thing-2-certificate-public-key" {
  description = "iot-thing-2-certificate-public-key"
  value       = aws_iot_certificate.iot-thing-2-certificate.public_key
  sensitive = true
}

output "iot-thing-2-certificate-private_key" {
  description = "iot-thing-2-certificate-private-key"
  value       = aws_iot_certificate.iot-thing-2-certificate.private_key
  sensitive = true

}

