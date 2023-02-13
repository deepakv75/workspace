#!/bin/bash
cd "/home/ubuntu/GETH/Miner-2"
geth --networkid 14333 --datadir ./data  --syncmode "full" --port 30301  --bootnodes "enode://1c224ab6bc45cd8faf9f7a80f3c32d51802aed6766268867a76dfbb032399ad79371d59fe8d6d0b061fe0d24cfdb695a62758498b30285c845ae32d531e44f99@172.31.38.10:30301" --allow-insecure-unlock --ipcdisable --authrpc.port 8551 --unlock "A4bA2bdDa1D8D321a18aaE295fcE73Cd3Aa6F9d7" --password password.txt --netrestrict "172.31.32.0/20" --mine console
