#!/bin/bash

if [ ! -d "/HealthcareService" ]
then
	sudo mkdir /HealthcareService
fi

sudo cd /app/
sudo unzip backend.zip
sudo cp backend/service/* /HealthcareService
sudo rm -rf /app
sud cp /HealthcareService
sudo pip3 install -r requirements.txt

