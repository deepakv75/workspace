#!/bin/bash
cd "/home/ubuntu/GETH/Miner-1"
geth --networkid 14333 --datadir ./data --syncmode "full" --port 30301 --bootnodes "enode://d5f32196dd49069213921af115ad6a159017cb5a7b38362e2b4c0cb3abe35ab419045386713c9854df65630670c9ace82b56e779c34efaff1fd64b07bf96eb49@172.31.36.181:30301" --allow-insecure-unlock --ipcdisable --authrpc.port 8551 --unlock "78becF813917CE73b9Fb988d49c232d88A2b092A" --password password.txt --netrestrict "172.31.32.0/20" --mine --miner.etherbase "78becF813917CE73b9Fb988d49c232d88A2b092A" console
