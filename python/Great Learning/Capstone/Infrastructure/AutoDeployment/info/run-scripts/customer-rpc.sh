#!/bin/bash
cd "/home/ubuntu/GETH/Customer-RPC"
geth --networkid 14333 --datadir ./data  --syncmode "full" --port 30301 --bootnodes "enode://1c224ab6bc45cd8faf9f7a80f3c32d51802aed6766268867a76dfbb032399ad79371d59fe8d6d0b061fe0d24cfdb695a62758498b30285c845ae32d531e44f99@172.31.38.10:30301" --allow-insecure-unlock --ipcdisable --http --http.addr "0.0.0.0" --http.vhosts "*" --http.api "admin,eth,miner,net,txpool,personal,web3" --http.corsdomain "*" --http.port 8545 --authrpc.port 8551 --unlock "0,1,2,3,4,5" --password password.txt --netrestrict "172.31.32.0/20" console
