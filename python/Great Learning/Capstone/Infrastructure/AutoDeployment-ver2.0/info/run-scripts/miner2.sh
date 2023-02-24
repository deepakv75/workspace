#!/bin/bash
cd "/home/ubuntu/GETH/Miner-2"
geth --networkid 14333 --datadir ./data  --syncmode "full" --port 30301  --bootnodes "enode://aa66d714e5809abc23565e1a4d734e09d2d4e94a1a2b5763499180b5bf6ad4f689d2d978584bf4a20d74f67e7929258f32574f8e33d2e35ccd1be97938f58c1e@172.31.22.234:30301" --allow-insecure-unlock --ipcdisable --authrpc.port 8551 --unlock "79e3E62529C125f629AbBa73179CB8946810daF3" --password password.txt --netrestrict "172.31.16.0/20" --mine --miner.etherbase "79e3E62529C125f629AbBa73179CB8946810daF3" console
