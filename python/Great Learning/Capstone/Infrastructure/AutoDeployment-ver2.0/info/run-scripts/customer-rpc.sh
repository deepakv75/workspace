#!/bin/bash
cd "/home/ubuntu/GETH/Customer-RPC"
geth --networkid 14333 --datadir ./data  --syncmode "full" --port 30301 --bootnodes "enode://d5f32196dd49069213921af115ad6a159017cb5a7b38362e2b4c0cb3abe35ab419045386713c9854df65630670c9ace82b56e779c34efaff1fd64b07bf96eb49@172.31.36.181:30301" --allow-insecure-unlock --ipcdisable --http --http.addr "0.0.0.0" --http.vhosts "*" --http.api "admin,eth,miner,net,txpool,personal,web3" --http.corsdomain "*" --http.port 8545 --authrpc.port 8551 --unlock "0" --password password.txt --netrestrict "172.31.32.0/20" console
