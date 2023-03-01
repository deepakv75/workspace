provider "aws" {
  region  = "ap-south-1"
  profile = "carzso"
}

resource "null_resource" "geth-prepare" {
  provisioner "local-exec" {
    command = "../scripts/create.sh"
  }
}

data "aws_subnet" "ECSubnet" {
  id = var.SubnetId
}

resource "aws_security_group" "ECServerSecurityGroup" {
  name        = "ECServerSecurityGroup"
  description = "Enable Ports"
  vpc_id      = var.VPCId

  ingress {
    description = "SSH from VPC"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  ingress {
    description = "HTTP RPC End Point"
    from_port   = 8545
    to_port     = 8545
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  ingress {
    description = "GETH Node Port"
    from_port   = 30301
    to_port     = 30305
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  ingress {
    description = "GETH Node Port"
    from_port   = 30301
    to_port     = 30305
    protocol    = "udp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  ingress {
    description = "HTTPS"
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  ingress {
    description = "HTTP"
    from_port   = 80
    to_port     = 80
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

  depends_on = [
    null_resource.geth-prepare
  ]
}

resource "tls_private_key" "pk" {
  algorithm = "RSA"
  rsa_bits  = 4096

  depends_on = [
    aws_security_group.ECServerSecurityGroup
  ]
}

resource "aws_key_pair" "ec2-server-key" {
  key_name   = var.KeyName # Create a "myKey" to AWS!!
  public_key = tls_private_key.pk.public_key_openssh

  depends_on = [
    tls_private_key.pk
  ]
}

resource "local_file" "ssh_key" {
  filename = "../ssh-key/${aws_key_pair.ec2-server-key.key_name}.pem"
  content  = tls_private_key.pk.private_key_pem

  depends_on = [
    aws_key_pair.ec2-server-key
  ]
}

resource "aws_network_interface" "Miner1NetworkInterface" {
  subnet_id       = var.SubnetId
  security_groups = [aws_security_group.ECServerSecurityGroup.id]

  depends_on = [
    aws_security_group.ECServerSecurityGroup
  ]

}

resource "aws_network_interface" "Miner2NetworkInterface" {
  subnet_id       = var.SubnetId
  security_groups = [aws_security_group.ECServerSecurityGroup.id]

  depends_on = [
    aws_security_group.ECServerSecurityGroup
  ]

}

resource "aws_network_interface" "AAI-RPCNetworkInterface" {
  subnet_id       = var.SubnetId
  security_groups = [aws_security_group.ECServerSecurityGroup.id]

  depends_on = [
    aws_security_group.ECServerSecurityGroup
  ]

}

resource "aws_network_interface" "Customer-RPCNetworkInterface" {
  subnet_id       = var.SubnetId
  security_groups = [aws_security_group.ECServerSecurityGroup.id]

  depends_on = [
    aws_security_group.ECServerSecurityGroup
  ]

}

resource "aws_instance" "AAI-RPC" {
  ami           = var.InstanceAMI
  instance_type = var.InstanceType
  key_name      = aws_key_pair.ec2-server-key.key_name

  network_interface {
    network_interface_id  = aws_network_interface.AAI-RPCNetworkInterface.id
    device_index          = 0
    delete_on_termination = false
  }
  user_data = file("install-geth.sh")
  tags = {
    Name = "AAI-RPC"
  }

  provisioner "local-exec" {
    command = "./modify.sh ${self.private_ip} ${data.aws_subnet.ECSubnet.cidr_block} ${var.InfoFolder}"
  }  

  connection {
    type        = "ssh"
    user        = "ubuntu"
    private_key = file("../ssh-key/${var.KeyName}.pem")
    host        = self.public_dns
  }


  provisioner "remote-exec" {
    inline = [
      "mkdir /home/ubuntu/${var.Network}",
    ]
  }

  provisioner "file" {
    source      = "../${var.Network}/${var.AAI-RPC}"
    destination = "/home/ubuntu/${var.Network}/${var.AAI-RPC}"
  }

  provisioner "file" {
    source      = "../${var.InfoFolder}/run-scripts/aai-rpc.sh"
    destination = "/home/ubuntu/aai-rpc.sh"
  }

  provisioner "remote-exec" {
    inline = [
        "chmod +x /home/ubuntu/aai-rpc.sh",
        ]
  }

  depends_on = [
    aws_network_interface.AAI-RPCNetworkInterface
   ]
}

data "aws_eip" "ElasticIpAllocationForAAI-RPC" {
  count = var.ElasticIPs ? 1 : 0
  public_ip = var.ElasticIpForAAI-RPC
}

resource "aws_eip_association" "AAI-RPC-ElasticIP" {
  count = var.ElasticIPs ? 1 : 0
  instance_id   = aws_instance.AAI-RPC.id
  allocation_id = data.aws_eip.ElasticIpAllocationForAAI-RPC[count.index].id
}

resource "aws_instance" "Miner1" {
  ami           = var.InstanceAMI
  instance_type = var.InstanceType
  key_name      = aws_key_pair.ec2-server-key.key_name

  network_interface {
    network_interface_id  = aws_network_interface.Miner1NetworkInterface.id
    device_index          = 0
    delete_on_termination = false
  }
  user_data = file("install-geth.sh")
  tags = {
    Name = "Miner1"
  }

  connection {
    type        = "ssh"
    user        = "ubuntu"
    private_key = file("../ssh-key/${var.KeyName}.pem")
    host        = self.public_dns
  }


  provisioner "remote-exec" {
    inline = [
      "mkdir /home/ubuntu/${var.Network}",
    ]
  }

  provisioner "file" {
    source      = "../${var.Network}/${var.Miner1}"
    destination = "/home/ubuntu/${var.Network}/${var.Miner1}"
  }

  provisioner "file" {
    source      = "../${var.InfoFolder}/run-scripts/miner1.sh"
    destination = "/home/ubuntu/miner1.sh"
  }

  provisioner "remote-exec" {
    inline = [
        "chmod +x /home/ubuntu/miner1.sh",
        ]
  }

  depends_on = [
    aws_network_interface.Miner1NetworkInterface,
    aws_instance.AAI-RPC
  ]
}


data "aws_eip" "ElasticIpAllocationForMiner-1" {
  count = var.ElasticIPs ? 1 : 0
  public_ip = var.ElasticIpForMiner-1
}

resource "aws_eip_association" "Miner-1-ElasticIP" {
  count = var.ElasticIPs ? 1 : 0
  instance_id   = aws_instance.Miner1.id
  allocation_id = data.aws_eip.ElasticIpAllocationForMiner-1[count.index].id
}

resource "aws_instance" "Miner2" {
  ami           = var.InstanceAMI
  instance_type = var.InstanceType
  key_name      = aws_key_pair.ec2-server-key.key_name

  network_interface {
    network_interface_id  = aws_network_interface.Miner2NetworkInterface.id
    device_index          = 0
    delete_on_termination = false
  }
  user_data = file("install-geth.sh")
  tags = {
    Name = "Miner2"
  }

  connection {
    type        = "ssh"
    user        = "ubuntu"
    private_key = file("../ssh-key/${var.KeyName}.pem")
    host        = self.public_dns
  }


  provisioner "remote-exec" {
    inline = [
      "mkdir /home/ubuntu/${var.Network}",
    ]
  }

  provisioner "file" {
    source      = "../${var.Network}/${var.Miner2}"
    destination = "/home/ubuntu/${var.Network}/${var.Miner2}"
  }

  provisioner "file" {
    source      = "../${var.InfoFolder}/run-scripts/miner2.sh"
    destination = "/home/ubuntu/miner2.sh"
  }

  provisioner "remote-exec" {
    inline = [
        "chmod +x /home/ubuntu/miner2.sh",
        ]
  }

  depends_on = [
    aws_network_interface.Miner2NetworkInterface,
    aws_instance.AAI-RPC
  ]
}

data "aws_eip" "ElasticIpAllocationForMiner-2" {
  count = var.ElasticIPs ? 1 : 0
  public_ip = var.ElasticIpForMiner-2
}

resource "aws_eip_association" "Miner-2-ElasticIP" {
  count = var.ElasticIPs ? 1 : 0
  instance_id   = aws_instance.Miner2.id
  allocation_id = data.aws_eip.ElasticIpAllocationForMiner-2[count.index].id
}

resource "aws_instance" "Customer-RPC" {
  ami           = var.InstanceAMI
  instance_type = var.InstanceType
  key_name      = aws_key_pair.ec2-server-key.key_name

  network_interface {
    network_interface_id  = aws_network_interface.Customer-RPCNetworkInterface.id
    device_index          = 0
    delete_on_termination = false
  }
  user_data = file("install-geth.sh")
  tags = {
    Name = "Customer-RPC"
  }

  connection {
    type        = "ssh"
    user        = "ubuntu"
    private_key = file("../ssh-key/${var.KeyName}.pem")
    host        = self.public_dns
  }


  provisioner "remote-exec" {
    inline = [
      "mkdir /home/ubuntu/${var.Network}",
    ]
  }

  provisioner "file" {
    source      = "../${var.Network}/${var.Customer-RPC}"
    destination = "/home/ubuntu/${var.Network}/${var.Customer-RPC}"
  }

  provisioner "file" {
    source      = "../${var.InfoFolder}/run-scripts/customer-rpc.sh"
    destination = "/home/ubuntu/customer-rpc.sh"
  }

  provisioner "remote-exec" {
    inline = [
        "chmod +x /home/ubuntu/customer-rpc.sh",
        ]
  }

  depends_on = [
    aws_network_interface.Customer-RPCNetworkInterface,
    aws_instance.AAI-RPC
  ]
}

data "aws_eip" "ElasticIpAllocationForCustomer-RPC" {
  count = var.ElasticIPs ? 1 : 0
  public_ip = var.ElasticIpForCustomer-RPC
}

resource "aws_eip_association" "Customer-RPC-ElasticIP" {
  count = var.ElasticIPs ? 1 : 0
  instance_id   = aws_instance.Customer-RPC.id
  allocation_id = data.aws_eip.ElasticIpAllocationForCustomer-RPC[count.index].id
}

resource "null_resource" "run-app" {
  provisioner "local-exec" {
    command = "chmod 400 ../ssh-key/${var.KeyName}.pem"
  }

  depends_on = [
    aws_instance.Miner1,
    aws_instance.Miner2,
    aws_instance.AAI-RPC,
    aws_instance.Customer-RPC
    ]

}


