resource "aws_iot_thing" "iot-thing-1" {
  name = var.iot-thing-1
  thing_type_name = aws_iot_thing_type.iot-thing-type.name
  depends_on = [
    aws_iot_thing_type.iot-thing-type
  ]
}

resource "aws_iot_thing_group_membership" "iot-thing-1-group" {
  thing_name       = aws_iot_thing.iot-thing-1.name
  thing_group_name = aws_iot_thing_group.iot-thing-subgroup.name
  depends_on = [
    aws_iot_thing.iot-thing-1,
    aws_iot_thing_group.iot-thing-group
  ]
}

resource "aws_iot_certificate" "iot-thing-1-certificate" {
  active = true
  provisioner "local-exec" {
    command = <<EOT
      mkdir ${path.module}/cert/${var.iot-thing-1}
      cd ${path.module}/cert/${var.iot-thing-1}
      wget https://www.amazontrust.com/repository/AmazonRootCA1.pem
    EOT
  }
  /*depends_on = [
    null_resource.folder-cert
  ]*/
}

resource "local_file" "iot-thing-1-certificate-pem" {
    content  = aws_iot_certificate.iot-thing-1-certificate.certificate_pem
    filename = "cert/${var.iot-thing-1}/certificate.pem.crt"
    depends_on = [
      aws_iot_certificate.iot-thing-1-certificate
    ]
}

resource "local_file" "iot-thing-1-certificate-private-key-pem" {
    content  = aws_iot_certificate.iot-thing-1-certificate.private_key
    filename = "cert/${var.iot-thing-1}/private.pem.key"
    depends_on = [
      aws_iot_certificate.iot-thing-1-certificate
    ]
}

resource "local_file" "iot-thing-1-certificate-public-key-pem" {
    content  = aws_iot_certificate.iot-thing-1-certificate.public_key
    filename = "cert/${var.iot-thing-1}/public.pem.key"
    depends_on = [
      aws_iot_certificate.iot-thing-1-certificate
    ]
}

resource "aws_iot_thing_principal_attachment" "iot-thing-1-certificate-attachment" {
  principal = aws_iot_certificate.iot-thing-1-certificate.arn
  thing     = aws_iot_thing.iot-thing-1.name
  depends_on = [
    aws_iot_thing.iot-thing-1,
    aws_iot_certificate.iot-thing-1-certificate
  ]
  
}

resource "aws_iot_policy_attachment" "iot-thing-1-certificate-policy-attachment" {
  policy = aws_iot_policy.iot-thing-policy.name
  target = aws_iot_certificate.iot-thing-1-certificate.arn
  depends_on = [
    aws_iot_certificate.iot-thing-1-certificate,
    aws_iot_policy.iot-thing-policy
  ]
}

output "iot-thing-1" {
  description = "iot-thing-1-arn"
  value       = aws_iot_thing.iot-thing-1.arn
}

output "iot-thing-1-type-name" {
  description = "iot-thing-1-type-name"
  value       = aws_iot_thing.iot-thing-1.thing_type_name
}

output "iot-thing-1-group-name" {
  description = "iot-thing-1-arn"
  value       = aws_iot_thing_group_membership.iot-thing-1-group.thing_group_name
}

output "iot-thing-1-certificate-arn" {
  description = "iot-thing-1-certificatearn"
  value       = aws_iot_certificate.iot-thing-1-certificate.arn

}

output "iot-thing-1-certificate-pem" {
  description = "iot-thing-1-certificate-pem"
  value       = aws_iot_certificate.iot-thing-1-certificate.certificate_pem
  sensitive = true
}

output "iot-thing-1-certificate-public-key" {
  description = "iot-thing-1-certificate-public-key"
  value       = aws_iot_certificate.iot-thing-1-certificate.public_key
  sensitive = true
}

output "iot-thing-1-certificate-private_key" {
  description = "iot-thing-1-certificate-private-key"
  value       = aws_iot_certificate.iot-thing-1-certificate.private_key
  sensitive = true

}

