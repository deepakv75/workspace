output "Miner1-Private-IP" {
  description = "Miner1 Private IP"
  value       = aws_instance.Miner1.private_ip
}
output "Miner1-Public-IP" {
  description = "Miner1 Public IP"
  value       = aws_instance.Miner1.public_ip
}
output "Miner2-Private-IP" {
  description = "Miner2 Private IP"
  value       = aws_instance.Miner2.private_ip
}
output "Miner2-Public-IP" {
  description = "Miner2 Public IP"
  value       = aws_instance.Miner2.public_ip
}
output "AAI-RPC-Private-IP" {
  description = "AAI-RPC Private IP"
  value       = aws_instance.AAI-RPC.private_ip
}
output "AAI-RPC-Public-IP" {
  description = "AAI-RPC Public IP"
  value       = aws_instance.AAI-RPC.public_ip
  depends_on = [
    aws_eip_association.AAI-RPC-ElasticIP
  ]
}
output "Customer-RPC-Private-IP" {
  description = "Customer-RPC Private IP"
  value       = aws_instance.Customer-RPC.private_ip
}
output "Customer-RPC-Public-IP" {
  description = "Customer-RPC Public IP"
  value       = aws_instance.Customer-RPC.public_ip
  depends_on = [
    aws_eip_association.Customer-RPC-ElasticIP
  ]
}
output "Subnet-CIDR" {
  description = "Subnet CIDR BLOCK"
  value       = data.aws_subnet.ECSubnet.cidr_block
}
