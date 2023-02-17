#!/bin/bash
cd "/home/ubuntu/GETH/Miner-2"
geth --networkid 14333 --datadir ./data  --syncmode "full" --port 30301  --bootnodes "enode://e1ac83ca0e46c83ef61ee483fbb4a377ee8fdc704178a42990ac16d1801274a57cc9a36319c5bd7850b7fbadea9861aaf7ecf4e0383e47985fd7d9ac09a53de6@172.31.43.47:30301" --allow-insecure-unlock --ipcdisable --authrpc.port 8551 --unlock "79e3E62529C125f629AbBa73179CB8946810daF3" --password password.txt --netrestrict "172.31.32.0/20" --mine --miner.etherbase "79e3E62529C125f629AbBa73179CB8946810daF3" console
