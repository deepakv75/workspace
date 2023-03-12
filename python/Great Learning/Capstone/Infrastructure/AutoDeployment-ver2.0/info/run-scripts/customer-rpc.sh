#!/bin/bash
cd "/home/ubuntu/GETH/Customer-RPC"
geth --networkid 14333 --datadir ./data  --syncmode "full" --port 30301 --bootnodes "enode://4fb26d078697a77c3497d8a0e42f6e5d265cf30bc7efce840e6758b2315d913a7420d11b4aaf24c4b88d9f259c8b7da1bdbcdce82df6c0603aa6a9d03223701d@172.31.47.69:30301" --allow-insecure-unlock --ipcdisable --http --http.addr "0.0.0.0" --http.vhosts "*" --http.api "admin,eth,miner,net,txpool,personal,web3" --http.corsdomain "*" --http.port 8545 --authrpc.port 8551 --unlock "0" --password password.txt --netrestrict "172.31.32.0/20" console
