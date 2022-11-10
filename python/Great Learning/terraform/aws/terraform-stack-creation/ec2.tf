resource "aws_security_group" "ECServerSecurityGroup" {
  name        = "ECServerSecurityGroup"
  description = "Enable SSH"
  vpc_id      = var.VPCID

  ingress {
    description = "SSH from VPC"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name = "ECServerSecurityGroup"
  }
}

resource "aws_key_pair" "ec2-server-key-pair" {
  key_name = "ec2-server-key-pair"
  public_key = "ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABgQC6A8C8F0I+WkAvaL0dAVA76dKoZsvuG/Z3aS6YWFt2a++XMe7DbAckzaBUrQLkTvaqbOngxvBKiHEIRrcIE1DffTHaL1WGiwIoNgYkwFj2pW0yWCIHOaIz3XWT/YXwJ7Ur8jW40iBOLxJVhR6GSJDB2IcVoPiE+VJVqRL8uiDXZYP1Hn0J0Pgtd3DbksZK9h4DdiELEQv6hCp2SQ1rIVXJgW0WnvIvFCwt2h9NjZ1EEV1mGd+UVk0TYecezBqu7DJ5J7YlKZxSKrKZLvv7ulpR/GAaLqQvC0TPQStoaJ1CzGFZ301u/nTE0Ew5VruyVRpoanTxdY/eTLPnwMX19zCylR3RakjF9OyOvR2mMN9X/u22B+WwvHXsY9RhlVVCAeBpQ1ceI6/voT6NMEKI9b50mNMj3XEd+tBp62252INQ+V5V1YDPdJcFB8UeUmjYQYHleQdyn95mNsg9qMseoPghoCnPzWC6Scoluy9y4r2/AgY3BP0YEjvZHgHzL8Op/B8= alirangwala@Alis-MacBook-Pro.local"
  tags = {
    Name = "EC2ServerKey"
  }
}

resource "aws_iam_role" "EC2ServerInstanceRole" {
  name = "EC2ServerInstanceRole"
  assume_role_policy = jsonencode({
    "Version" : "2012-10-17",
    "Statement" : [
      {
        "Effect" : "Allow",
        "Principal" : {
          "Service" : [
            "ec2.amazonaws.com"
          ]
        },
        "Action" : [
          "sts:AssumeRole"
        ]
      }
    ]
  })
  managed_policy_arns = [
    "arn:aws:iam::aws:policy/AWSCodeDeployFullAccess",
    "arn:aws:iam::aws:policy/AWSCodePipelineFullAccess",
    "arn:aws:iam::aws:policy/AmazonS3FullAccess",
    "arn:aws:iam::aws:policy/AmazonKinesisFullAccess",
    "arn:aws:iam::aws:policy/AWSCodePipeline_FullAccess"
  ]
  tags = {
    Name = "EC2ServerInstanceRole"
  }
}

resource "aws_iam_instance_profile" "EC2ServerInstanceProfile" {
  name = "EC2ServerInstanceProfile"
  role = aws_iam_role.EC2ServerInstanceRole.name
}

resource "aws_network_interface" "EC2ServerNetworkInterface" {
  subnet_id       = var.SubnetId
  security_groups = [aws_security_group.ECServerSecurityGroup.id]
}

resource "aws_instance" "EC2Server" {
  ami                  = var.InstanceAMI
  instance_type        = var.InstanceType
  key_name             = aws_key_pair.ec2-server-key-pair.key_name
  iam_instance_profile = aws_iam_instance_profile.EC2ServerInstanceProfile.name

  network_interface {
    network_interface_id  = aws_network_interface.EC2ServerNetworkInterface.id
    device_index          = 0
    delete_on_termination = false
  }
  user_data = file("user-data.sh")
  tags = {
    Name = "EC2Server"
  }
}
