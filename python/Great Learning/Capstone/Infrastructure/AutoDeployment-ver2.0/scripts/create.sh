#!/bin/bash
PWD=$(pwd)
SCRIPT_DIR=$( cd -- "$( dirname -- "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )
BASE_DIR=$( dirname -- "${SCRIPT_DIR[0]}" )
cd "$BASE_DIR"
source "./scripts/variables.sh"

# Create Network Folder Structure
rm -rf $NETWORK
mkdir $NETWORK
mkdir $NETWORK/$MINER1
echo $PASSWORD >> $NETWORK/$MINER1/password.txt
mkdir $NETWORK/$MINER2
echo $PASSWORD >> $NETWORK/$MINER2/password.txt
mkdir $NETWORK/$AAI_RPC
for i in {1..4}
do
    echo $PASSWORD >> $NETWORK/$AAI_RPC/password.txt
done
mkdir $NETWORK/$CUSTOMER_RPC
for i in {1..6}
do
    echo $PASSWORD >> $NETWORK/$CUSTOMER_RPC/password.txt
done

# Updating accounts in genesis.json and stored in network folder
sed  "s/#network-id#/$NETWORK_ID/; s/#miner1#/$MINER1_ADDR/; s/#miner2#/$MINER2_ADDR/; s/#aai#/$AAI_ADDR/; s/#airline1#/$AIRLINE1_ADDR/; s/#airline2#/$AIRLINE2_ADDR/; s/#airline3#/$AIRLINE3_ADDR/; s/#customer1#/$CUSTOMER1_ADDR/; s/#customer2#/$CUSTOMER2_ADDR/; s/#customer3#/$CUSTOMER3_ADDR/; s/#customer4#/$CUSTOMER4_ADDR/; s/#customer5#/$CUSTOMER5_ADDR/; s/#customer6#/$CUSTOMER6_ADDR/" "./genesis/$GENESIS_FILE_NAME" > "$NETWORK/$GENESIS_FILE_NAME"

# Initalize the all the nodes
output=$(geth --datadir ./$NETWORK/$MINER1/data init ./$NETWORK/$GENESIS_FILE_NAME 2>&1)
output=$(geth --datadir ./$NETWORK/$MINER2/data init ./$NETWORK/$GENESIS_FILE_NAME 2>&1)
output=$(geth --datadir ./$NETWORK/$AAI_RPC/data init ./$NETWORK/$GENESIS_FILE_NAME 2>&1)
output=$(geth --datadir ./$NETWORK/$CUSTOMER_RPC/data init ./$NETWORK/$GENESIS_FILE_NAME 2>&1)

output=$(bootnode -nodekey ./$NETWORK/$AAI_RPC/data/geth/nodekey --writeaddress 2>&1)
ENODE="enode://$output@\$1:$AAI_RPC_PORT"
echo $ENODE > ./$INFO_FOLDER/enode.txt

# Creating Account for Miner1
cp ./utc/miner1-utc/* ./$NETWORK/$MINER1/data/keystore/

# Creating Account for Miner2
cp ./utc/miner2-utc/* ./$NETWORK/$MINER2/data/keystore/

# Creating Account for Aviation Authority of India
cp ./utc/aai-utc/* ./$NETWORK/$AAI_RPC/data/keystore/

# Creating Account for Airline1
cp ./utc/customer-utc/* ./$NETWORK/$CUSTOMER_RPC/data/keystore/


# Creating  Scripts
rm -rf $INFO_FOLDER/run-scripts
mkdir $INFO_FOLDER/run-scripts

# AAI RPC Run Script
echo "#!/bin/bash" >> $INFO_FOLDER/run-scripts/aai-rpc.sh
echo "cd \"/home/ubuntu/$NETWORK/$AAI_RPC\"" >> $INFO_FOLDER/run-scripts/aai-rpc.sh
echo "geth --networkid $NETWORK_ID --datadir ./data  --syncmode \"full\" --port $AAI_RPC_PORT --allow-insecure-unlock --ipcdisable --http --http.addr \"0.0.0.0\" --http.vhosts \"*\" --http.api \"admin,eth,miner,net,txpool,personal,web3\" --http.corsdomain \"*\" --http.port $AAI_RPC_HTTPRPC_PORT --authrpc.port $AAI_RPC_AUTHRPC_PORT --unlock \"0,1,2,3\" --password password.txt --netrestrict \"\$2\" console" >> $INFO_FOLDER/run-scripts/aai-rpc.sh

# Miner1 Run Script
echo "#!/bin/bash" >> $INFO_FOLDER/run-scripts/miner1.sh
echo "cd \"/home/ubuntu/$NETWORK/$MINER1\"" >> $INFO_FOLDER/run-scripts/miner1.sh
echo "geth --networkid $NETWORK_ID --datadir ./data --syncmode \"full\" --port $MINER1_PORT --bootnodes \"$ENODE\" --allow-insecure-unlock --ipcdisable --authrpc.port $MINER1_AUTHRPC_PORT --unlock \"$MINER1_ADDR\" --password password.txt --netrestrict \"\$2\" --mine --miner.etherbase \"$MINER1_ADDR\" console" >> $INFO_FOLDER/run-scripts/miner1.sh

# Miner2 Run Script
echo "#!/bin/bash" >> $INFO_FOLDER/run-scripts/miner2.sh
echo "cd \"/home/ubuntu/$NETWORK/$MINER2\"" >> $INFO_FOLDER/run-scripts/miner2.sh
echo "geth --networkid $NETWORK_ID --datadir ./data  --syncmode \"full\" --port $MINER2_PORT  --bootnodes \"$ENODE\" --allow-insecure-unlock --ipcdisable --authrpc.port $MINER2_AUTHRPC_PORT --unlock \"$MINER2_ADDR\" --password password.txt --netrestrict \"\$2\" --mine --miner.etherbase \"$MINER2_ADDR\" console" >> $INFO_FOLDER/run-scripts/miner2.sh

# Customer RPC Run Script
echo "#!/bin/bash" >> $INFO_FOLDER/run-scripts/customer-rpc.sh
echo "cd \"/home/ubuntu/$NETWORK/$CUSTOMER_RPC\"" >> $INFO_FOLDER/run-scripts/customer-rpc.sh
echo "geth --networkid $NETWORK_ID --datadir ./data  --syncmode \"full\" --port $CUSTOMER_RPC_PORT --bootnodes \"$ENODE\" --allow-insecure-unlock --ipcdisable --http --http.addr \"0.0.0.0\" --http.vhosts \"*\" --http.api \"admin,eth,miner,net,txpool,personal,web3\" --http.corsdomain \"*\" --http.port $CUSTOMER_RPC_HTTPRPC_PORT --authrpc.port $CUSTOMER_RPC_AUTHRPC_PORT --unlock \"0,1,2,3,4,5\" --password password.txt --netrestrict \"\$2\" console" >> $INFO_FOLDER/run-scripts/customer-rpc.sh