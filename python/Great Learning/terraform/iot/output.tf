
output "iot-thing-type-arn" {
  description = "iot-thing-type-arn"
  value       = aws_iot_thing_type.iot-thing-type.arn

}

output "iot-thing-group-arn" {
  description = "iot-thing-group-arn"
  value       = aws_iot_thing_group.iot-thing-group.arn
}

output "iot-thing-subgroup-arn" {
  description = "iot-thing-subgroup-arn"
  value       = aws_iot_thing_group.iot-thing-subgroup.arn
}

output "iot-device-1" {
  description = "iot-device-1-arn"
  value       = aws_iot_thing.iot-device-1.arn
}

output "iot-device-1-type-name" {
  description = "iot-device-1-type-name"
  value       = aws_iot_thing.iot-device-1.thing_type_name
}

output "iot-device-1-group-name" {
  description = "iot-device-1-arn"
  value       = aws_iot_thing_group_membership.iot-device-1-group.thing_group_name
}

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

output "iot-device-2" {
  description = "iot-device-2-arn"
  value       = aws_iot_thing.iot-device-2.arn
}

output "iot-device-2-type-name" {
  description = "iot-device-2-type-name"
  value       = aws_iot_thing.iot-device-2.thing_type_name
}

output "iot-device-2-group-name" {
  description = "iot-device-2-arn"
  value       = aws_iot_thing_group_membership.iot-device-2-group.thing_group_name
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

output "iot-device-endpoint" {
  description = "iot-device-endpoint"
  value = data.aws_iot_endpoint.aws-account.endpoint_address
}


