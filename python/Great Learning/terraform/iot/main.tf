provider "aws" {
  profile = "carzso"
}

resource "null_resource" "folder_cert" {
  provisioner "local-exec" {
    command = "mkdir ${path.module}/cert"
    
  }
  provisioner "local-exec" {
    when    = destroy
    command = "rm -rf ${path.module}/cert"
  }
  
}

