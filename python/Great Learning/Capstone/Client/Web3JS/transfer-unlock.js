const Web3 = require('web3');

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
    await web3.eth.personal.unlockAccount(deepak_address, "123456")
        .then(console.log('Account unlocked!'));
    
    // Creating transactions
    txn = {
        from: deepak_address,
        to: alira_address,
        value: 1000000000000000
    };

    // using the promise
    await web3.eth.sendTransaction(txn)
    .then((receipt)=>{
        console.log(receipt)
    });

    // using the promise
    await web3.eth.sendTransaction(txn)
    .then((receipt)=>{
        console.log(receipt)
    });

    // using the event emitter
    web3.eth.sendTransaction(txn)
    .on('transactionHash', (hash) => {
        console.log("Transaction Hash: "+hash);
    })
    .on('receipt', (receipt) => {
        console.log("Transaction Receipt: "+JSON.stringify(receipt));
    })
    .on('error', console.error); // If a out of gas error, the second parameter is the receipt.
        
}

// Calling send ethers
sendEther();