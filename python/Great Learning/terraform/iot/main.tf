provider "aws" {
  profile = "carzso"
}


resource "null_resource" "folder-cert" {
  
  /*provisioner "local-exec" {
    command = "mkdir ${path.module}/cert"
    
  }*/

  provisioner "local-exec" {
    when = destroy
    command = <<EOT
      rm ${path.module}/cert/iot-thing-1/AmazonRootCA1.pem
      rm ${path.module}/cert/iot-thing-2/AmazonRootCA1.pem
    EOT
    
  }
  
}

resource "null_resource" "run-app" {
provisioner "local-exec" {
    command = "python3 ./src/Main.py"
}

  depends_on = [
    null_resource.upload-data
  ]
}


