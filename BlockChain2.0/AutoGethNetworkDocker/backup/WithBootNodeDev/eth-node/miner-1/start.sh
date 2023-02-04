#!/bin/bash
set -e
sleep 3
geth init "/root/genesis.json"
sleep 3
echo "$@"
geth "$@"