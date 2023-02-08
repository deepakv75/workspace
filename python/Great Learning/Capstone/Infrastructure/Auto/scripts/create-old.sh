#!/bin/bash
source variables.sh

# Create Network Folder Structure
mkdir $NETWORK
mkdir $NETWORK/$MINER_NODE_1
echo $PASSWORD >> $NETWORK/$MINER_NODE_1/password.txt
mkdir $NETWORK/$MINER_NODE_2
echo $PASSWORD >> $NETWORK/$MINER_NODE_2/password.txt
mkdir $NETWORK/$BOOT_NODE
mkdir $NETWORK/$MEMBER_NODE
for i in {1..4}
do
    echo $PASSWORD >> $NETWORK/$MEMBER_NODE/password.txt
done
rm -rf info

# Create Accounts in each Folder (2 minder and 4 customer)
# geth --datadir ./$NETWORK/$MINER_NODE_1/data account new --password <(echo $PASSWORD) >> $LOG 2>&1 
# geth --datadir ./$NETWORK/$MINER_NODE_1/data account new --password <(echo $PASSWORD) | awk '/0x/ {print $6}'

# Creating Account for miner node 1
output=$(geth --datadir ./$NETWORK/$MINER_NODE_1/data account new --password <(echo $PASSWORD) 2>&1)
echo "$output" >> $LOG
ADDR_MINER_NODE_1=$(echo "$output" | awk '/0x/ {print $6}' | awk 'sub(/^.{2}/,"")')

# Creating Account for miner node 2
output=$(geth --datadir ./$NETWORK/$MINER_NODE_2/data account new --password <(echo $PASSWORD) 2>&1)
echo "$output" >> $LOG
ADDR_MINER_NODE_2=$(echo "$output" | awk '/0x/ {print $6}' | awk 'sub(/^.{2}/,"")')

# Creating Accounts for member node

# Account 1
output=$(geth --datadir ./$NETWORK/$MEMBER_NODE/data account new --password <(echo $PASSWORD) 2>&1)
echo "$output" >> $LOG
ADDR_1_MEMBER_NODE=$(echo "$output" | awk '/0x/ {print $6}' | awk 'sub(/^.{2}/,"")')

# Account 2
output=$(geth --datadir ./$NETWORK/$MEMBER_NODE/data account new --password <(echo $PASSWORD) 2>&1)
echo "$output" >> $LOG
ADDR_2_MEMBER_NODE=$(echo "$output" | awk '/0x/ {print $6}' | awk 'sub(/^.{2}/,"")')

# Account 3
output=$(geth --datadir ./$NETWORK/$MEMBER_NODE/data account new --password <(echo $PASSWORD) 2>&1)
echo "$output" >> $LOG
ADDR_3_MEMBER_NODE=$(echo "$output" | awk '/0x/ {print $6}' | awk 'sub(/^.{2}/,"")')

# Account 4
output=$(geth --datadir ./$NETWORK/$MEMBER_NODE/data account new --password <(echo $PASSWORD) 2>&1)
echo "$output" >> $LOG
ADDR_4_MEMBER_NODE=$(echo "$output" | awk '/0x/ {print $6}' | awk 'sub(/^.{2}/,"")')


# updating miner address in the genis file and copy it to network folder
sed  "s/#network-id#/$NETWORK_ID/; s/#addr-miner-node-1#/$ADDR_MINER_NODE_1/; s/#addr-miner-node-2#/$ADDR_MINER_NODE_2/; s/#addr-1-member-node#/$ADDR_1_MEMBER_NODE/; s/#addr-2-member-node#/$ADDR_2_MEMBER_NODE/; s/#addr-3-member-node#/$ADDR_3_MEMBER_NODE/; s/#addr-4-member-node#/$ADDR_4_MEMBER_NODE/" "genesis.json" > "$NETWORK/genesis.json"

# Creating boot node

# Initializing boot node
bootnode -genkey "$NETWORK/$BOOT_NODE/boot.key"

# Running boot node
bootnode -nodekey "$NETWORK/$BOOT_NODE/boot.key" -verbosity 3 -addr $IP:$PORT_BOOT_NODE >> $LOG 2>&1 &

# Sleep to wait for the node to up
sleep 5

#ENODE=$(grep "enode" "$LOG" | awk -F"@" '{print $1}')@$IP:$PORT_BOOT_NODE
ENODE=$(grep "enode" "$LOG")

# Creating Member Node

# Initializing Member Node
geth --datadir ./$NETWORK/$MEMBER_NODE/data init ./$NETWORK/genesis.json >> $LOG 2>&1

# Running Member Node
geth --networkid $NETWORK_ID --datadir ./$NETWORK/$MEMBER_NODE/data --bootnodes "$ENODE" --port $PORT_MEMBER_NODE --syncmode "full" --http --allow-insecure-unlock --http.corsdomain "*" --http.api "eth,web3,net,admin,personal" --http.port $HTTP_PORT_MEMBER_NODE --authrpc.port $AUTHRPC_PORT_MEMBER_NODE --unlock "0,1,2,3" --password ./$NETWORK/$MEMBER_NODE/password.txt >> $LOG 2>&1 &

# Sleep to wait for the member node to up
sleep 5

# Creating Miner Nodes

# Initializing Miner Node 1
geth --datadir ./$NETWORK/$MINER_NODE_1/data init ./$NETWORK/genesis.json >> $LOG 2>&1

# Running Miner Node 1
geth --networkid $NETWORK_ID --datadir ./$NETWORK/$MINER_NODE_1/data --bootnodes "$ENODE" --port $PORT_MINER_NODE_1 --syncmode "full" --http --allow-insecure-unlock --http.corsdomain "*" --http.api "eth,web3,net,admin,personal" --http.port $HTTP_PORT_MINER_NODE_1 --authrpc.port $AUTHRPC_PORT_MINER_NODE_1 --unlock "0x$ADDR_MINER_NODE_1
" --password ./$NETWORK/$MINER_NODE_1/password.txt --mine >> $LOG 2>&1 &

# Sleep to wait for the miner node 1 to up
sleep 5

# Initializing Miner Node 2
geth --datadir ./$NETWORK/$MINER_NODE_2/data init ./$NETWORK/genesis.json >> $LOG 2>&1

# Running Miner Node 2
geth --networkid $NETWORK_ID --datadir ./$NETWORK/$MINER_NODE_2/data --bootnodes "$ENODE" --port $PORT_MINER_NODE_2 --syncmode "full" --http --allow-insecure-unlock --http.corsdomain "*" --http.api "eth,web3,net,admin,personal" --http.port $HTTP_PORT_MINER_NODE_2 --authrpc.port $AUTHRPC_PORT_MINER_NODE_2 --unlock "0x$ADDR_MINER_NODE_2
" --password ./$NETWORK/$MINER_NODE_2/password.txt --mine >> $LOG 2>&1 &

# Sleep to wait for the miner node 2dd to up
sleep 5

echo ""
echo "Boot Node Running : $ENODE"
echo ""
echo "Member Node Running : http://$IP:$HTTP_PORT_MEMBER_NODE"
echo "Member 1 Address : 0x$ADDR_1_MEMBER_NODE"
echo "Member 2 Address : 0x$ADDR_2_MEMBER_NODE"
echo "Member 3 Address : 0x$ADDR_3_MEMBER_NODE"
echo "Member 4 Address : 0x$ADDR_4_MEMBER_NODE"
echo ""
echo "Member Node Running : http://$IP:$HTTP_PORT_MINER_NODE_1"
echo "Miner 1 Address: 0x$ADDR_MINER_NODE_1"
echo ""
echo "Member Node Running : http://$IP:$HTTP_PORT_MINER_NODE_2"
echo "Miner 2 Address: 0x$ADDR_MINER_NODE_2"


