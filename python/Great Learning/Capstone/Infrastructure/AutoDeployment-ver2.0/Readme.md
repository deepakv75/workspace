# Terraform - (Infrastructure as Code)


![Screenshot](Architecture.vpd.png)

## Project Structure

* **genesis** - This folder contains the genesis.json template to be use to create the newtork. There are couple of place holder in genesis.json to be replace by actual values during deployment.

* **GETH** - This folder is a dynamic folder created by create.sh script. This folder contains all the geth folders for each server (ref. architecture diagram)
    *  AAI-RPC - folder to be copy to AAI-RPC EC2
    *  Customer-RPC - folder too be copy to Customer-RPC EC2
    *  Miner-1 - folder to be copy to Miner-1 EC2
    *  Miner-2 - folder to be copy to Miner-2 EC2
    *  genesis.json - final gensis file

* **info** - This folder is a output folder of create.sh script which contains
    *  keystore - All the UTC file for all the accounts
    *  run-scripts - All the scripts files for each server where "$1" AAI-RPC private IP and "$2" subnet would be replace by terraform script modify.sh after creating the servers.
    *  address.txt - Contains all the addresses for each account
    *  enode.txt - Contains enode of AAI-RPC which also used as bootnode 

* **script** - This folder contains the main shell script 'create.sh' which will create the whole network.
    *  create.sh - This is the main script which is responsible to create the whole network on the local machine in GETH folder. 
        *  It create all the folders for each server
        *  Copy all utc's from 'utc' folder to respective geth folder
        *  Replace the place holder in genesis.json template and save the final genesis.json in GETH folder
        *  Intialize all the folders with the final gensis
        *  Get the enode from AAI-RPC folder after initialize 
        *  create info folder and create keystore folder for store all the utc's to be uploaded to Metamask
        *  Create address.txt to list all the accounts for a quick reference
        *  Create enode.txt to save the enode of AAI-RPC
        *  Create a run-scripts folder to save geth startup commands to be stored in seperate scripts for each sever like aai-rpc.sh, customer-rpc.sh, miner1.sh and miner2.sh
    *  variables.sh - Contains all the setting required for create.sh
* **ssh** - This folder contains ssh pem download via a terraform deployment for connecting all the servers

* **terraform** - This folder contains complete code for terraform to create the complete network
    *  main.tf - Main.tf contains the whole terraform code for creating the whole network on AWS cloud. Before running terraform, we need to open "variables.tf" and change "VPC" and "Subnet". Following are the steps
        *  It execute "create.sh" whihc will create the whole network
        *  It will create the AWS EC2 instance for AAI-RPC and install the geth with the help of install-geth.sh (ref userdata)
        *  It will then get the Private IP and Subnet of AAI-RPC and replace place holder "$1" for private ip and "$2" for subnet in  all the scripts in info/run-scripts folder
        *  It will then upload the GETH/AAI-RPC folder AAI-RPC
        *  It will then upload info/run-scripts/aai-rpc.sh to server root and change the mode to "+x" to make it executable
        *  It will then create all the servers Customer-RPC, Miner-1 and Miner-2 and copy their respective geth folder from GETH folder and copy respective sh file from info/run-scripts to the root of each server
    *  variables.tf - Contains all the settings for main.tf
    *  output.tf - Contains all the output of main.tf
    *  install-geth.sh - Contains all the commands to be execute on EC2 machine to install geth
    *  modify.sh - modify and replace private ip and subnet in all the scripts in info/run-script folder

<br />   
#### Run the project - (Before running change the aws profile in main.tf, VPC and subnet in variablet.tf)

```> cd terraform```<br /> 
```> terraform init```<br /> 
```> terraform plan```<br /> 
```> terraform apply```<br />


* **Reference** - Please ref page no. 37 of main "capastone.docx" for manual setup of this infrastructure, which will guide you to step by step method to create network manually 