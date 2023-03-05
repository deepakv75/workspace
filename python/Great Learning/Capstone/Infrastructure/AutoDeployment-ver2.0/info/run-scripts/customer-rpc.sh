#!/bin/bash
cd "/home/ubuntu/GETH/Customer-RPC"
geth --networkid 14333 --datadir ./data  --syncmode "full" --port 30301 --bootnodes "enode://6560cac110af37f27f86faba3a7de2fc9b21a24da93301138b99eb374d028ba8e51fa7dfee09892569f6caa557e5bc1c1ec317475c66298930efb09b251c2c0c@172.31.38.23:30301" --allow-insecure-unlock --ipcdisable --http --http.addr "0.0.0.0" --http.vhosts "*" --http.api "admin,eth,miner,net,txpool,personal,web3" --http.corsdomain "*" --http.port 8545 --authrpc.port 8551 --unlock "0" --password password.txt --netrestrict "172.31.32.0/20" console
