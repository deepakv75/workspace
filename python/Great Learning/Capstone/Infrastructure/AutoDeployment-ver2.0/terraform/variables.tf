variable "VPCId" {
  description = "Default VPC Id"
  type        = string
  default     = "vpc-0fdcc2736719f0bc2"
}

variable "SubnetId" {
  description = "Default Subnet Id"
  type        = string
  default     = "subnet-0ea5c75ac0a0f4bcc"
}

variable "InstanceAMI" {
  description = "EC2 instance AMI"
  type        = string
  default     = "ami-0f8ca728008ff5af4"
}

variable "InstanceType" {
  description = "EC2 server instance type"
  type        = string
  default     = "t2.micro"
}

variable "TagKey" {
  description = "Tag Key"
  type        = string
  default     = "Name"
}

variable "TagValue" {
  description = "Tag Key Value"
  type        = string
  default     = "Private-BlockChain-GETH"
}

variable "KeyName" {
  description = "Key Value Pair for Private BlockChain GETH EC2"
  type        = string
  default     = "gethaws"
}

variable "ElasticIPs" {
  description = "Allow Elastic IP's or not"
  type        = string
  default     = true
}

variable "ElasticIpForAAI-RPC" {
  description = "Elastic IP Allocation ID for AAI-RPC"
  type        = string
  default     = "13.126.39.6"
}

variable "ElasticIpForCustomer-RPC" {
  description = "Elastic IP Allocation ID for Customer-RPC"
  type        = string
  default     = "13.126.184.66"
}

variable "ElasticIpForMiner-1" {
  description = "Elastic IP Allocation ID for Customer-RPC"
  type        = string
  default     = "3.7.26.147"
}

variable "ElasticIpForMiner-2" {
  description = "Elastic IP Allocation ID for Customer-RPC"
  type        = string
  default     = "65.1.179.173"
}

variable "Network" {
  description = "Miner1 Folder Name"
  type        = string
  default     = "GETH"
}

variable "Miner1" {
  description = "Miner1 Folder Name"
  type        = string
  default     = "Miner-1"
}

variable "Miner2" {
  description = "Miner1 Folder Name"
  type        = string
  default     = "Miner-2"
}

variable "AAI-RPC" {
  description = "Miner1 Folder Name"
  type        = string
  default     = "AAI-RPC"
}

variable "Customer-RPC" {
  description = "Miner1 Folder Name"
  type        = string
  default     = "Customer-RPC"
}

variable "InfoFolder" {
  description = "Miner1 Folder Name"
  type        = string
  default     = "info"
}
