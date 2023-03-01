#!/bin/bash
cd "/home/ubuntu/GETH/Miner-2"
geth --networkid 14333 --datadir ./data  --syncmode "full" --port 30301  --bootnodes "enode://d7aa06eef3d8224b564352019a722eb642783631a133b8c45b013194e201fe725175dda38e14ea0a67b154c9775a180f82fc8a1bf79a1a34af13c9a96dbc843d@172.31.35.28:30301" --allow-insecure-unlock --ipcdisable --authrpc.port 8551 --unlock "79e3E62529C125f629AbBa73179CB8946810daF3" --password password.txt --netrestrict "172.31.32.0/20" --mine --miner.etherbase "79e3E62529C125f629AbBa73179CB8946810daF3" console
