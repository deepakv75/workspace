const Web3 = require('web3');
const { count } = require('console');

// Connecting the RPC-Provider
const web3 = new Web3("http://localhost:8545"); 


// Addresses
deepak_address ='0x10297c8905B4c3762385dD2CBa6810856521235a';
alira_address = '0x471042971fd441d75cafa3dd30a94d864df08229';

// Async Function to send ethers
sendEther = async() =>{

    await web3.eth.getChainId()
        .then((res) => console.log("GetChainID: "+res));
    
    const balanceFrom = await web3.utils.fromWei(await web3.eth.getBalance(deepak_address), 'ether');
    const balanceTo = await web3.utils.fromWei(await web3.eth.getBalance(alira_address), 'ether');
    
    console.log(`The balance of ${deepak_address} is: ${balanceFrom} ETH`);
    console.log(`The balance of ${alira_address} is: ${balanceTo} ETH`);    

    console.log(`Attempting to send transaction from ${deepak_address} to ${alira_address}`);
    
    // Unlock deepak account for send transaction
    // Load the UTC file
    var jsonFile;
    await fs.readFile("./keystore/UTC--2023-02-17T02-20-11.154769000Z--10297c8905b4c3762385dd2cba6810856521235a")
        .then((data) =>{
            jsonFile = JSON.parse(data);
        })
        .catch((err) => {
            console.log('Error in read');
        })

    const deepak = web3.eth.accounts.decrypt(jsonFile, "123456")
    
    var nonce;
    await web3.eth.getTransactionCount(deepak_address)
        .then((count) => {
            nonce = count;
        })
    const chain_Id = "6677";
    
    var gPrice
    await web3.eth.getGasPrice()
    .then((res) => {
        gPrice = res;
    });
    
    // Creating transactions
    txn = {
        from : deepak_address,
        to: alira_address,
        value: 10000000000,
        nonce: nonce,
        chainId: chain_Id,
        gasPrice: gPrice,
    };

    
    await web3.eth.estimateGas(txn)
        .then((gas) => {
            console.log(gas)
            txn.gas = gas;
        })
    
    
    signedTxn = await web3.eth.accounts.signTransaction(txn, deepak.privateKey)
    
    const createReceipt = await web3.eth.sendSignedTransaction(signedTxn.rawTransaction);
    console.log(createReceipt)

}

// Calling send ethers
sendEther();