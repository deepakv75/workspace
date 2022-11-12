provider "aws" {
  profile = "carzso"
}


resource "null_resource" "folder_cert" {
  /*provisioner "local-exec" {
    command = "mkdir ${path.module}/cert"
    
  }*/
  provisioner "local-exec" {
    when    = destroy
    command = <<-EOT
      rm ${path.module}/cert/${var.iot-thing-1}/AmazonRootCA1.pem
      rm ${path.module}/cert/${var.iot-thing-2}/AmazonRootCA1.pem
    EOT
  }
}