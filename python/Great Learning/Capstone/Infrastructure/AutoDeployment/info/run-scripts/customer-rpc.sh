#!/bin/bash
cd "/home/ubuntu/GETH/Customer-RPC"
geth --networkid 14333 --datadir ./data  --syncmode "full" --port 30301 --bootnodes "enode://e1ac83ca0e46c83ef61ee483fbb4a377ee8fdc704178a42990ac16d1801274a57cc9a36319c5bd7850b7fbadea9861aaf7ecf4e0383e47985fd7d9ac09a53de6@172.31.43.47:30301" --allow-insecure-unlock --ipcdisable --http --http.addr "0.0.0.0" --http.vhosts "*" --http.api "admin,eth,miner,net,txpool,personal,web3" --http.corsdomain "*" --http.port 8545 --authrpc.port 8551 --unlock "0,1,2,3,4,5" --password password.txt --netrestrict "172.31.32.0/20" console
