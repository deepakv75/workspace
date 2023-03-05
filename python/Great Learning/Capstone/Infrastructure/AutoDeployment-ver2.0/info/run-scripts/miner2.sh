#!/bin/bash
cd "/home/ubuntu/GETH/Miner-2"
geth --networkid 14333 --datadir ./data  --syncmode "full" --port 30301  --bootnodes "enode://6560cac110af37f27f86faba3a7de2fc9b21a24da93301138b99eb374d028ba8e51fa7dfee09892569f6caa557e5bc1c1ec317475c66298930efb09b251c2c0c@172.31.38.23:30301" --allow-insecure-unlock --ipcdisable --authrpc.port 8551 --unlock "79e3E62529C125f629AbBa73179CB8946810daF3" --password password.txt --netrestrict "172.31.32.0/20" --mine --miner.etherbase "79e3E62529C125f629AbBa73179CB8946810daF3" console
