#!/bin/bash
cd "/home/ubuntu/GETH/Miner-1"
geth --networkid 14333 --datadir ./data --syncmode "full" --port 30301 --bootnodes "enode://d7aa06eef3d8224b564352019a722eb642783631a133b8c45b013194e201fe725175dda38e14ea0a67b154c9775a180f82fc8a1bf79a1a34af13c9a96dbc843d@172.31.35.28:30301" --allow-insecure-unlock --ipcdisable --authrpc.port 8551 --unlock "78becF813917CE73b9Fb988d49c232d88A2b092A" --password password.txt --netrestrict "172.31.32.0/20" --mine --miner.etherbase "78becF813917CE73b9Fb988d49c232d88A2b092A" console
