
output "iot_certificate_device_1_arn" {
  description = "iot_certificate_arn"
  value       = aws_iot_certificate.iot_certificate_device_1.arn

}

output "iot_certificate_certificate_device_1_pem" {
  description = "iot_certificate_certificate_pem"
  value       = aws_iot_certificate.iot_certificate_device_1.certificate_pem
  sensitive = true
}

output "iot_certificate_certificate_device_1_public_key" {
  description = "iot_certificate_certificate_public_key"
  value       = aws_iot_certificate.iot_certificate_device_1.public_key
  sensitive = true
}

output "iot_certificate_certificate_device_1_private_key" {
  description = "iot_certificate_certificate_private_key"
  value       = aws_iot_certificate.iot_certificate_device_1.private_key
  sensitive = true

}

output "iot_certificate_device_2_arn" {
  description = "iot_certificate_arn"
  value       = aws_iot_certificate.iot_certificate_device_2.arn

}

output "iot_certificate_certificate_device_2_pem" {
  description = "iot_certificate_certificate_pem"
  value       = aws_iot_certificate.iot_certificate_device_2.certificate_pem
  sensitive = true
}

output "iot_certificate_certificate_device_2_public_key" {
  description = "iot_certificate_certificate_public_key"
  value       = aws_iot_certificate.iot_certificate_device_2.public_key
  sensitive = true
}

output "iot_certificate_certificate_device_2_private_key" {
  description = "iot_certificate_certificate_private_key"
  value       = aws_iot_certificate.iot_certificate_device_2.private_key
  sensitive = true

}



