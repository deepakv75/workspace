#!/bin/bash
cd "/home/ubuntu/GETH/Customer-RPC"
geth --networkid 14333 --datadir ./data  --syncmode "full" --port 30301 --bootnodes "enode://aa66d714e5809abc23565e1a4d734e09d2d4e94a1a2b5763499180b5bf6ad4f689d2d978584bf4a20d74f67e7929258f32574f8e33d2e35ccd1be97938f58c1e@172.31.22.234:30301" --allow-insecure-unlock --ipcdisable --http --http.addr "0.0.0.0" --http.vhosts "*" --http.api "admin,eth,miner,net,txpool,personal,web3" --http.corsdomain "*" --http.port 8545 --authrpc.port 8551 --unlock "0" --password password.txt --netrestrict "172.31.16.0/20" console
