#! /bin/bash
ip=$(echo $1 | sed 's/\//\\\//g')
cidr=$(echo $2 | sed 's/\//\\\//g')
info=$3
sed -i ".backup" "s/\$1/$ip/; s/\$2/$cidr/" ../$info/run-scripts/miner1.sh
sed -i ".backup" "s/\$1/$ip/; s/\$2/$cidr/" ../$info/run-scripts/miner2.sh
sed -i ".backup" "s/\$1/$ip/; s/\$2/$cidr/" ../$info/run-scripts/aai-rpc.sh
sed -i ".backup" "s/\$1/$ip/; s/\$2/$cidr/" ../$info/run-scripts/customer-rpc.sh