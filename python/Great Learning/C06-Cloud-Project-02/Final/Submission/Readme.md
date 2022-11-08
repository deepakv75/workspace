# C06-Cloud-Project-02 - Cloud Formation Stack

## Project Structure

* **Task-1** - This folder comprises of the files for Task-1 - Cloud formation of EC2, Kinesis data stream, DynamoDB and SNS on AWS

    * **m03p02-cloudformation-Task-1.template** - Cloud formation template file for creating - 

        *  Security Group for EC2
        *  Instance Profile for EC2
        *  Instance Role witn Managed Policy
            *  CodeDeployFullAccess
            *  S3FullAccess
            *  KinesisFullAccess
            *  CodePilelineFullAcess
        *  EC2 Instance (with script for installing code deployment agent)
        *  Kinesis Data Stream
        *  SNS Topic
        *  DynamoDB Table

* **Task-2** - This folder comprises of the files for Task-2 - Cloud formation of EC2, Kinesis data stream, DynamoDB, SNS and S3 Bucket on AWS and code files for Task-2

    * **m03p02-cloudformation-Task-2.template** - Cloud formation template file for creating - 
        *  Security Group for EC2
        *  Instance Profile for EC2
        *  Instance Role witn Managed Policy
            *  CodeDeployFullAccess
            *  S3FullAccess
            *  KinesisFullAccess
            *  CodePilelineFullAcess
        *  EC2 Instance (with script for installing code deployment agent)
        *  Kinesis Data Stream
        *  SNS Topic
        *  DynamoDB Table
        *  S3 Bucket
    
    * **m03p02-cloudformation-codedeployment.template** - Cloud formation template files for deployment creating - 
        *  Code Deployment Service Role
            *  CodeDeployRole
        *  Code Deployment Application
        *  Code Deployment Group
            *  Deployment

    * **src** - This folder has all the code files for Task-2 
        * **m03p02** - This folder has all the code files for code deployment (yml + scripts) and  application to be deployed on EC2
            * **appspec.yml** - Deployment configuration for code deployment
            * **scripts** - This folder has all the scripts for code deployment
                * **pre-install.sh** - Installing python3 and pip3
                * **post-install.sh** - Installing application on EC2
                * **app-start.sh** - Starting application (not getting used yet)
                * **app-stop.sh** - Stpping application (not getting used yet)
            * **raw_data.py** - For generating random temperature data and push to kinesis data stream
            * **requirents.text** - For installing boto3 python libraries
        * **anomaly_detection.py** - Lambda function code (invoke by kinesis trigger) for receving data from Kinesis data stream, finding anomalies, storing anomalies in Dynamodb and sending SNS notification to subscribed SNS topic
* **Task-3** - This folder comprises of the files for Task-2 - Cloud formation of EC2, Kinesis data stream, DynamoDB, SNS, S3 Bucket, Lamda function along with Kinesis Trigger on AWS and code files for Task-3

    * **m03p02-cloudformation-Task-3.template** - Cloud formation template files for creating - 
        *  Security Group for EC2
        *  Instance Profile for EC2
        *  Instance Role witn Managed Policy
            *  CodeDeployFullAccess
            *  S3FullAccess
            *  KinesisFullAccess
            *  CodePilelineFullAcess
        *  EC2 Instance (with script for installing code deployment agent)
        *  Kinesis Data Stream
        *  SNS Topic
        *  DynamoDB Table
        *  S3 Bucket
        *  Lambda Log Group
        *  Lambda Customer Managed Role (for LambdaExecution and Cloudwatch)
        *  Lambda Exectution Role with Managed policies
            *  DynamoDBFullAcess
            *  SNSFullAccess
            *  KinesisFullAccess
            *  LambdaBasicExecutionRole
            *  LambdaCustomeMangeRole
        *  Lambda Functio (with inline code replacing SNS Arn)
        *  Lambda Kinesis Trigger

    
    * **m03p02-cloudformation-codedeployment.template** - Cloud formation template files for deployment creating - 
        *  Code Deployment Service Role
             *  CodeDeployRole
        *  Code Deployment Application
        *  Code Deployment Group
            *  Deployment
    
    * **src** - This folder has all the code files for Task-2 
        * **m03p02** - This folder has all the code files for code deployment (yml + scripts) and  application to be deployed on EC2
            * **appspec.yml** - Deployment configuration for code deployment
            * **scripts** - This folder has all the scripts for code deployment
                * **pre-install.sh** - Installing python3 and pip3
                * **post-install.sh** - Installing application on EC2
                * **app-start.sh** - Starting application (not getting used yet)
                * **app-stop.sh** - Stpping application (not getting used yet)
            * **raw_data.py** - For generating random temperature data and push to kinesis data stream
            * **requirents.text** - For installing boto3 python libraries
        * **anomaly_detection.py** - Lambda function code (invoke by kinesis trigger) for receving data from Kinesis data stream, finding anomalies, storing anomalies in Dynamodb and sending SNS notification to subscribed SNS topic

* **ACSEMAR22_DEEPAK_VERMA_PROJECT2.pdf** - This file contains all the screenshorts of AWS implementation of the project in different sections
    *  Task - 1 
        1)	Cloud Formation Summary Page 
        2)	Created EC2 instance
        3)  Created Kinesis data stream
        4)  Created SNS Arn
        5)  Created subscription and accepted subscription through mail
    *  Task - 2 
        1)	Cloud Formation Summary Page 
        2)	Empty S3 Bucket
        3)  S3 directory after uploading application
        4)  S3 directory after uploading appsec.yml
        5)  Successful CodeDeploy operation summary page
        6)  Anomaly data pushed in DynamoDB
        7)  SNS Notification
    *  Task - 3 
        1)	Cloud Formation Summary Page 
        2)	Lambda Handler
        3)  Successful CodeDeploy operation summary page
        4)  Anomaly data pushed in DynamoDB
        5)  SNS Notification

    <br />
* **Steps for creating cloud formation stack on AWS Console**   
    *   Steps
        1) Replace 'VPCId' and 'SubnetId' with your AWS account default VPC and Subnet ID's 
        2) Goto Cloud Formation service on AWS console
        3) Goto Create Stack
        4) Upload template file and click next
        5) Specify stack details - stack name and parameters values and click next
        6) Configure stack optiosn- tags, permission (leave as it is), stack failure options (choose Roll back all the stack resource), leave advance options and click next
        7) Review Stack - Review the stack summary and click check box mentioning 'I acknowledge that AWS CloudFormation might create IAM resources with custom names' in Capabilities block and click next
        8) Stack creatin started
        9) Wait for all the Resources to be created, once stack created you can see on the output tab all the services information and the stack title become green.

* **Steps for creating cloud formation stack on AWS Cli**   
    *   Steps
        1) Replace 'VPCId' and 'SubnetId' with your AWS account default VPC and Subnet ID's 
        2) ```aws cloudformation create-stack --stack-name mp03p02 --template-body file://mm03p02-cloudformation-Task-3.template --capabilities CAPABILITY_NAMED_IAM```
        3) AWS stack would be creating 

* **Steps for deleteing cloud formation stack on AWS Console**   
    *   Steps
        1) Goto Cloud Formation Stacks
        2) Select Stack you want to delete
        3) Click 'Delete' button 
        4) Stack will be deleted 

* **Steps for deleteing cloud formation stack on AWS Cli**   
    *   Steps
        1) ```aws cloudformation delete-stack --stack-name mp03p02```
        2) Stack would be deleted

<br />   
#### Run the project - Run this in EC2 Instance

```> python3 raw_data.py```

Lambda Handler would initated by Kinesis trigger when Kinsis received data from raw_data.py. Lambda Handler would start finding the anomalies, stored in Dynamodb table and send a SNS notification

    
 
  