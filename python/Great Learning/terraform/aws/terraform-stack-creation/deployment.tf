resource "aws_codedeploy_app" "CodeDeployApplication" {
  compute_platform = "Server"
  name             = "demo-codedeploy-app"
  tags = {
    Name = "CodeDeployApplication"
  }
}

resource "aws_codedeploy_deployment_group" "CodeDeploymentGroup" {
  app_name              = aws_codedeploy_app.CodeDeployApplication.name
  deployment_group_name = "demo-codedeploy-group"
  service_role_arn      = aws_iam_role.CodeDeployServiceRole.arn

  ec2_tag_set {
    ec2_tag_filter {
      key   = var.TagKey
      type  = "KEY_AND_VALUE"
      value = var.TagValue
    }
  }
  
  provisioner "local-exec" {
    command = "aws deploy create-deployment --cli-input-json file://code-deployment.json --profile carzso --region us-east-1"
  }
  depends_on = [
    aws_instance.EC2Server,
    aws_codedeploy_app.CodeDeployApplication,
    aws_s3_object.S3BucketObject
  ]
}

resource "aws_iam_role" "CodeDeployServiceRole" {
  name = "CodeDeployServiceRole"
  assume_role_policy = jsonencode({
    "Version" : "2012-10-17",
    "Statement" : [
      {
        "Sid" : "",
        "Effect" : "Allow",
        "Principal" : {
          "Service" : "codedeploy.amazonaws.com"
        },
        "Action" : "sts:AssumeRole"
      }
    ]
  })
  managed_policy_arns = [
    "arn:aws:iam::aws:policy/service-role/AWSCodeDeployRole"
  ]
  tags = {
    Name = "CodeDeployServiceRole"
  }
}