resource "null_resource" "upload-data" {
provisioner "local-exec" {
    command = "python3 ./data/csv-split-upload-panda-for-terra.py"
}

  depends_on = [
    aws_iot_topic_rule.iot-topic-rule
  ]
}