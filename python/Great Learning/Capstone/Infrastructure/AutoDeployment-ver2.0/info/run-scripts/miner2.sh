#!/bin/bash
cd "/home/ubuntu/GETH/Miner-2"
geth --networkid 14333 --datadir ./data  --syncmode "full" --port 30301  --bootnodes "enode://4fb26d078697a77c3497d8a0e42f6e5d265cf30bc7efce840e6758b2315d913a7420d11b4aaf24c4b88d9f259c8b7da1bdbcdce82df6c0603aa6a9d03223701d@172.31.47.69:30301" --allow-insecure-unlock --ipcdisable --authrpc.port 8551 --unlock "79e3E62529C125f629AbBa73179CB8946810daF3" --password password.txt --netrestrict "172.31.32.0/20" --mine --miner.etherbase "79e3E62529C125f629AbBa73179CB8946810daF3" console
