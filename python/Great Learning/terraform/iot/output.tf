output "iot_certificate_id" {
  description = "iot_certificate_id"
  value       = aws_iot_certificate.iot_certificate.id

}

output "iot_certificate_arn" {
  description = "iot_certificate_arn"
  value       = aws_iot_certificate.iot_certificate.arn

}

output "iot_certificate_certificate_pem" {
  description = "iot_certificate_certificate_pem"
  value       = aws_iot_certificate.iot_certificate.certificate_pem
  sensitive = true
}

output "iot_certificate_certificate_public_key" {
  description = "iot_certificate_certificate_public_key"
  value       = aws_iot_certificate.iot_certificate.public_key
  sensitive = true
}

output "iot_certificate_certificate_private_key" {
  description = "iot_certificate_certificate_private_key"
  value       = aws_iot_certificate.iot_certificate.private_key
  sensitive = true

}

output "iot_certificate_certificate_arn" {
  description = "iot_certificate_certificate_private_arn"
  value       = aws_iot_certificate.iot_certificate.arn

}

output "iot_certificate_certificate_active" {
  description = "iot_certificate_certificate_private_active"
  value       = aws_iot_certificate.iot_certificate.active

}

output "iot_certificate_certificate_csr" {
  description = "iot_certificate_certificate_csr"
  value       = aws_iot_certificate.iot_certificate.csr

}

resource "local_file" "certificate_pem" {
    content  = aws_iot_certificate.iot_certificate.certificate_pem
    filename = "certificate.pem.crt"
}

resource "local_file" "private_pem" {
    content  = aws_iot_certificate.iot_certificate.private_key
    filename = "private.pem.key"
}

resource "local_file" "public_pem" {
    content  = aws_iot_certificate.iot_certificate.public_key
    filename = "public.pem.key"
}