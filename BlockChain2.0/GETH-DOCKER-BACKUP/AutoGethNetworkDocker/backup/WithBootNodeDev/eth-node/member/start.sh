#!/bin/bash
set -e
sleep 3
geth --datadir "/root/data" init "/root/genesis.json"
sleep 3
echo "$@"
geth "$@"