variable "VPCId" {
  description = "Default VPC Id"
  type        = string
  default     = "vpc-0ea9159792d342269"
}

variable "SubnetId" {
  description = "Default Subnet Id"
  type        = string
  default     = "subnet-0f9100e7b17f8a8f5"
}

variable "InstanceAMI" {
  description = "EC2 instance AMI"
  type        = string
  default     = "ami-0557a15b87f6559cf"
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
  default     = false
}

variable "ElasticIpForAAI-RPC" {
  description = "Elastic IP Allocation ID for AAI-RPC"
  type        = string
  default     = "13.126.39.6"
}

variable "ElasticIpForCustomer-RPC" {
  description = "Elastic IP Allocation ID for Customer-RPC"
  type        = string
  default     = "13.234.210.207"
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
