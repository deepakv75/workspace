variable "VPCID" {
  description = "default VPC Id from aws"
  type = string
  default = "vpc-0e2225937c9dca39d"
}

variable "SubnetId" {
  description = "Default Subnet Id"
  type        = string
  default     = "subnet-0e42ad10002d72f2e"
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

variable "S3Bucket" {
  description = "S3 Bucket"
  type = string
  default = "s3-demo-bucket-terraform"
}

variable "S3CodeZip" {
  description = "S3 code zip file storage"
  type = string
  default = "raw-data-application.zip"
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