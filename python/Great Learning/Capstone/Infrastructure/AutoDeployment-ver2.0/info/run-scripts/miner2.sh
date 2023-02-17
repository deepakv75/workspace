#!/bin/bash
cd "/home/ubuntu/GETH/Miner-2"
geth --networkid 14333 --datadir ./data  --syncmode "full" --port 30301  --bootnodes "enode://be7f04ba3ff0e2371226e1809952d360bc4695e7333ca6e99e94841e729c89de2c44dd2b13d76f3814a24c8dc8726333ca80b23fbf32c1c4fb14df0eea44bd64@172.31.45.18:30301" --allow-insecure-unlock --ipcdisable --authrpc.port 8551 --unlock "79e3E62529C125f629AbBa73179CB8946810daF3" --password password.txt --netrestrict "172.31.32.0/20" --mine --miner.etherbase "79e3E62529C125f629AbBa73179CB8946810daF3" console
