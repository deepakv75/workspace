#!/bin/bash

if [ ! -d "/home/ubuntu/m03p02" ]
then
	sudo mkdir /home/ubuntu/m03p02
fi

sudo pwd
sudo mv /raw_data.py /home/ubuntu/m03p02/
sudo mv /requirements.txt /home/ubuntu/m03p02/
sudo rm -rf /scripts
sudo rm /appspec.yml
sudo pip3 install -r /home/ubuntu/m03p02/requirements.txt
