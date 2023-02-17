#!/bin/bash
cd "/home/ubuntu/GETH/Customer-RPC"
geth --networkid 14333 --datadir ./data  --syncmode "full" --port 30301 --bootnodes "enode://be7f04ba3ff0e2371226e1809952d360bc4695e7333ca6e99e94841e729c89de2c44dd2b13d76f3814a24c8dc8726333ca80b23fbf32c1c4fb14df0eea44bd64@172.31.45.18:30301" --allow-insecure-unlock --ipcdisable --http --http.addr "0.0.0.0" --http.vhosts "*" --http.api "admin,eth,miner,net,txpool,personal,web3" --http.corsdomain "*" --http.port 8545 --authrpc.port 8551 --unlock "0,1,2,3,4,5" --password password.txt --netrestrict "172.31.32.0/20" console
