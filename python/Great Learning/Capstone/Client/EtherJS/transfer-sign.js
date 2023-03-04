const ethers = require("ethers");
const fs = require('fs/promises');

// Connecting the RPC-Provider
const provider = new ethers.providers.JsonRpcProvider("http://localhost:8545");
console.log(provider.connection);

// Addresses
deepak_address ='0x10297c8905B4c3762385dD2CBa6810856521235a';
alira_address = '0x471042971fd441d75cafa3dd30a94d864df08229';
var chain_Id = 6677;

// Async Function to send ethers
sendEther = async() =>{

    // Load the UTC file
    var jsonFile;
    await fs.readFile("./keystore/UTC--2023-02-17T02-20-11.154769000Z--10297c8905b4c3762385dd2cba6810856521235a")
        .then((data) =>{
            jsonFile = data;
        })
        .catch((err) => {
            console.log('Error in read');
        })

    // Load the private key for deepak account
    const wallet = await new ethers.Wallet.fromEncryptedJson(jsonFile, "123456");
    const walletSigner = await wallet.connect(provider)
    
    // Get nonce for the deepak
    var nonce = await walletSigner.getTransactionCount();

    // Creating transactions
    txn = {
        to: alira_address,
        value: 1000000000000000,
        chainId: chain_Id,
        nonce: nonce,
        gasPrice: await walletSigner.getGasPrice(),
    };

    txn.gasLimit = await walletSigner.estimateGas(txn);
  
    // Signing the transaction
    await walletSigner.signTransaction(txn)
        .then(signedTxn =>{
            // Sending the signed transactions
            provider.sendTransaction(signedTxn)
                .then(txnResponse =>{
                    txnResponse.wait()
                        .then((txnReceipt) => {
                            console.log(txnReceipt)
                            provider.getBalance(deepak_address).then((balance) =>{
                                console.log(ethers.utils.formatEther(balance));
                            });
                            provider.getBalance(alira_address).then((balance) =>{
                                console.log(ethers.utils.formatEther(balance));
                            });
                            
                        })
                        .catch((err)=>{
                            console.log(err.message)
                        })
                })
                .catch((err)=>{
                    console.log(err.message)
                })
        })
        .catch((err)=>{
            console.log(err.message)
        })
    
}

// Calling send ethers
sendEther();

