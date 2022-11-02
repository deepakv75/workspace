#!/bin/bash

if [ ! -d "/home/ubuntu/C06-Cloud-Project-02" ]
then
	sudo mkdir /home/ubuntu/C06-Cloud-Project-02
fi

sudo pwd
sudo mv /raw_data.py /home/ubuntu/C06-Cloud-Project-02/
sudo rm -rf /scripts
sudo rm /appspec.yml
