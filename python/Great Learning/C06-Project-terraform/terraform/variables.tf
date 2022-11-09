variable "VPCId" {
  description = "Default VPC Id"
  type        = string
  default     = "vpc-0c94af4a58f4d853d"
}

variable "SubnetId" {
  description = "Default Subnet Id"
  type        = string
  default     = "subnet-01dc81651b368db2b"
}

variable "InstanceAMI" {
  description = "EC2 instance AMI"
  type        = string
  default     = "ami-0ee23bfc74a881de5"
}

variable "InstanceType" {
  description = "EC2 server instance type"
  type        = string
  default     = "t2.micro"
}

variable "LambdaFuncName" {
  description = "Lambda Function Name"
  type        = string
  default     = "anomaly-detection"
}

variable "TagKey" {
  description = "Tag Key"
  type        = string
  default     = "Name"
}

variable "TagValue" {
  description = "Tag Key Value"
  type        = string
  default     = "EC2Server"
}

variable "S3Bucket" {
  description = "S3 Bucket"
  type        = string
  default     = "m03p02-bucket"
}

variable "S3CodeZip" {
  description = "S3 Bucket Code Zip"
  type        = string
  default     = "m03p02.zip"
}
