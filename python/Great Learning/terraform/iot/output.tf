
output "iot-device-1-certificate-arn" {
  description = "iot-device-1-certificatearn"
  value       = aws_iot_certificate.iot-device-1-certificate.arn

}

output "iot-device-1-certificate-pem" {
  description = "iot-device-1-certificate-pem"
  value       = aws_iot_certificate.iot-device-1-certificate.certificate_pem
  sensitive = true
}

output "iot-device-1-certificate-public-key" {
  description = "iot-device-1-certificate-public-key"
  value       = aws_iot_certificate.iot-device-1-certificate.public_key
  sensitive = true
}

output "iot-device-1-certificateprivate_key" {
  description = "iot-device-1-certificate-private-key"
  value       = aws_iot_certificate.iot-device-1-certificate.private_key
  sensitive = true

}

output "iot-device-2-certificate-arn" {
  description = "iot-device-2-certificate-arn"
  value       = aws_iot_certificate.iot-device-2-certificate.arn

}

output "iot-device-2-certificate-pem" {
  description = "iot-device-2-certificate-pem"
  value       = aws_iot_certificate.iot-device-2-certificate.certificate_pem
  sensitive = true
}

output "iot-device-2-certificate-public-key" {
  description = "iot-device-2-certificate-public-key"
  value       = aws_iot_certificate.iot-device-2-certificate.public_key
  sensitive = true
}

output "iot-device-2-certificate-private-key" {
  description = "iot-device-2-certificate-private-key"
  value       = aws_iot_certificate.iot-device-2-certificate.private_key
  sensitive = true

}



