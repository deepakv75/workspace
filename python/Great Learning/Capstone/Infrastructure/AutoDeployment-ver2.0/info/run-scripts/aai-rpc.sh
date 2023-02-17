#!/bin/bash
cd "/home/ubuntu/GETH/AAI-RPC"
geth --networkid 14333 --datadir ./data  --syncmode "full" --port 30301 --allow-insecure-unlock --ipcdisable --http --http.addr "0.0.0.0" --http.vhosts "*" --http.api "admin,eth,miner,net,txpool,personal,web3" --http.corsdomain "*" --http.port 8545 --authrpc.port 8551 --unlock "0,1,2,3" --password password.txt --netrestrict "172.31.32.0/20" console
