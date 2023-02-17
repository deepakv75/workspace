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
rm -rf $INFO_FOLDER
mkdir $INFO_FOLDER
mkdir $INFO_FOLDER/keystore

# Creating Account for Miner1
output=$(geth --datadir ./$NETWORK/$MINER1/data account new --password <(echo $PASSWORD) 2>&1)
MINER1_ADDR=$(echo "$output" | awk '/0x/ {print $6}' | awk 'sub(/^.{2}/,"")')
MINER1_UTC=$(echo "$output" | awk '/data/ {print $7}' | awk 'sub(/^.{0}/,"")')
echo "$MINER1_ADDR - Miner1" >> ./info/address.txt
cp ./$MINER1_UTC ./$INFO_FOLDER/keystore/Miner1-UTC

# Creating Account for Miner2
output=$(geth --datadir ./$NETWORK/$MINER2/data account new --password <(echo $PASSWORD) 2>&1)
MINER2_ADDR=$(echo "$output" | awk '/0x/ {print $6}' | awk 'sub(/^.{2}/,"")')
MINER2_UTC=$(echo "$output" | awk '/data/ {print $7}' | awk 'sub(/^.{0}/,"")')
echo "$MINER2_ADDR - Miner2" >> ./info/address.txt
cp ./$MINER2_UTC ./$INFO_FOLDER/keystore/Miner2-UTC

# Creating Account for Aviation Authority of India
output=$(geth --datadir ./$NETWORK/$AAI_RPC/data account new --password <(echo $PASSWORD) 2>&1)
AAI_ADDR=$(echo "$output" | awk '/0x/ {print $6}' | awk 'sub(/^.{2}/,"")')
AAI_UTC=$(echo "$output" | awk '/data/ {print $7}' | awk 'sub(/^.{0}/,"")')
echo "$AAI_ADDR - Aviation Authority OF India" >> ./info/address.txt
cp ./$AAI_UTC ./$INFO_FOLDER/keystore/AAI-UTC

# Creating Account for Airline1
output=$(geth --datadir ./$NETWORK/$AAI_RPC/data account new --password <(echo $PASSWORD) 2>&1)
AIRLINE1_ADDR=$(echo "$output" | awk '/0x/ {print $6}' | awk 'sub(/^.{2}/,"")')
AIRLINE1_UTC=$(echo "$output" | awk '/data/ {print $7}' | awk 'sub(/^.{0}/,"")')
echo "$AIRLINE1_ADDR - Airline1" >> ./info/address.txt
cp ./$AIRLINE1_UTC ./$INFO_FOLDER/keystore/Airline1-UTC

# Creating Account for Airline2
output=$(geth --datadir ./$NETWORK/$AAI_RPC/data account new --password <(echo $PASSWORD) 2>&1)
AIRLINE2_ADDR=$(echo "$output" | awk '/0x/ {print $6}' | awk 'sub(/^.{2}/,"")')
AIRLINE2_UTC=$(echo "$output" | awk '/data/ {print $7}' | awk 'sub(/^.{0}/,"")')
echo "$AIRLINE2_ADDR - Airline2" >> ./info/address.txt
cp ./$AIRLINE2_UTC ./$INFO_FOLDER/keystore/Airline2-UTC

# Creating Account for Airline3
output=$(geth --datadir ./$NETWORK/$AAI_RPC/data account new --password <(echo $PASSWORD) 2>&1)
AIRLINE3_ADDR=$(echo "$output" | awk '/0x/ {print $6}' | awk 'sub(/^.{2}/,"")')
AIRLINE3_UTC=$(echo "$output" | awk '/data/ {print $7}' | awk 'sub(/^.{0}/,"")')
echo "$AIRLINE3_ADDR - Airline3" >> ./info/address.txt
cp ./$AIRLINE3_UTC ./$INFO_FOLDER/keystore/Airline3-UTC

# Creating Account for Customer1
output=$(geth --datadir ./$NETWORK/$CUSTOMER_RPC/data account new --password <(echo $PASSWORD) 2>&1)
CUSTOMER1_ADDR=$(echo "$output" | awk '/0x/ {print $6}' | awk 'sub(/^.{2}/,"")')
CUSTOMER1_UTC=$(echo "$output" | awk '/data/ {print $7}' | awk 'sub(/^.{0}/,"")')
echo "$CUSTOMER1_ADDR - Customer1" >> ./info/address.txt
cp ./$CUSTOMER1_UTC ./$INFO_FOLDER/keystore/Customer1-UTC

# Creating Account for Customer2
output=$(geth --datadir ./$NETWORK/$CUSTOMER_RPC/data account new --password <(echo $PASSWORD) 2>&1)
CUSTOMER2_ADDR=$(echo "$output" | awk '/0x/ {print $6}' | awk 'sub(/^.{2}/,"")')
CUSTOMER2_UTC=$(echo "$output" | awk '/data/ {print $7}' | awk 'sub(/^.{0}/,"")')
echo "$CUSTOMER2_ADDR - Customer2" >> ./info/address.txt
cp ./$CUSTOMER2_UTC ./$INFO_FOLDER/keystore/Customer2-UTC

# Creating Account for Customer3
output=$(geth --datadir ./$NETWORK/$CUSTOMER_RPC/data account new --password <(echo $PASSWORD) 2>&1)
CUSTOMER3_ADDR=$(echo "$output" | awk '/0x/ {print $6}' | awk 'sub(/^.{2}/,"")')
CUSTOMER3_UTC=$(echo "$output" | awk '/data/ {print $7}' | awk 'sub(/^.{0}/,"")')
echo "$CUSTOMER3_ADDR - Customer3" >> ./info/address.txt
cp ./$CUSTOMER3_UTC ./$INFO_FOLDER/keystore/Customer3-UTC

# Creating Account for Customer4
output=$(geth --datadir ./$NETWORK/$CUSTOMER_RPC/data account new --password <(echo $PASSWORD) 2>&1)
CUSTOMER4_ADDR=$(echo "$output" | awk '/0x/ {print $6}' | awk 'sub(/^.{2}/,"")')
CUSTOMER4_UTC=$(echo "$output" | awk '/data/ {print $7}' | awk 'sub(/^.{0}/,"")')
echo "$CUSTOMER4_ADDR - Customer4" >> ./info/address.txt
cp ./$CUSTOMER4_UTC ./$INFO_FOLDER/keystore/Customer4-UTC

# Creating Account for Customer5
output=$(geth --datadir ./$NETWORK/$CUSTOMER_RPC/data account new --password <(echo $PASSWORD) 2>&1)
CUSTOMER5_ADDR=$(echo "$output" | awk '/0x/ {print $6}' | awk 'sub(/^.{2}/,"")')
CUSTOMER5_UTC=$(echo "$output" | awk '/data/ {print $7}' | awk 'sub(/^.{0}/,"")')
echo "$CUSTOMER5_ADDR - Customer5" >> ./info/address.txt
cp ./$CUSTOMER5_UTC ./$INFO_FOLDER/keystore/Customer5-UTC

# Creating Account for Customer6
output=$(geth --datadir ./$NETWORK/$CUSTOMER_RPC/data account new --password <(echo $PASSWORD) 2>&1)
CUSTOMER6_ADDR=$(echo "$output" | awk '/0x/ {print $6}' | awk 'sub(/^.{2}/,"")')
CUSTOMER6_UTC=$(echo "$output" | awk '/data/ {print $7}' | awk 'sub(/^.{0}/,"")')
echo "$CUSTOMER6_ADDR - Customer6" >> ./info/address.txt
cp ./$CUSTOMER6_UTC ./$INFO_FOLDER/keystore/Customer6-UTC

# Updating accounts in genesis.json and stored in network folder
sed  "s/#network-id#/$NETWORK_ID/; s/#miner1#/$MINER1_ADDR/; s/#miner2#/$MINER2_ADDR/; s/#aai#/$AAI_ADDR/; s/#airline1#/$AIRLINE1_ADDR/; s/#airline2#/$AIRLINE2_ADDR/; s/#airline3#/$AIRLINE3_ADDR/; s/#customer1#/$CUSTOMER1_ADDR/; s/#customer2#/$CUSTOMER2_ADDR/; s/#customer3#/$CUSTOMER3_ADDR/; s/#customer4#/$CUSTOMER4_ADDR/; s/#customer5#/$CUSTOMER5_ADDR/; s/#customer6#/$CUSTOMER6_ADDR/" "./genesis/$GENESIS_FILE_NAME" > "$NETWORK/$GENESIS_FILE_NAME"

# Initalize the all the nodes
output=$(geth --datadir ./$NETWORK/$MINER1/data init ./$NETWORK/$GENESIS_FILE_NAME 2>&1)
output=$(geth --datadir ./$NETWORK/$MINER2/data init ./$NETWORK/$GENESIS_FILE_NAME 2>&1)
output=$(geth --datadir ./$NETWORK/$AAI_RPC/data init ./$NETWORK/$GENESIS_FILE_NAME 2>&1)
output=$(geth --datadir ./$NETWORK/$CUSTOMER_RPC/data init ./$NETWORK/$GENESIS_FILE_NAME 2>&1)

output=$(bootnode -nodekey ./$NETWORK/$AAI_RPC/data/geth/nodekey --writeaddress 2>&1)
ENODE="enode://$output@\$1:$AAI_RPC_PORT"
echo $ENODE >> ./$INFO_FOLDER/enode.txt

# Creating  Scripts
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