const ethers = require("ethers");

// Connecting the RPC-Provider
const provider = new ethers.providers.JsonRpcProvider("http://localhost:8545");
console.log(provider.connection);

// Addresses
deepak_address ='0x10297c8905B4c3762385dD2CBa6810856521235a';
alira_address = '0x471042971fd441d75cafa3dd30a94d864df08229';

// Async Function to send ethers
sendEther = async() =>{

    // Unlock deepak account for send transaction
    const signer = await provider.getSigner(deepak_address);
    await signer.unlock('123456').then(res=>console.log(res));

    // Creating transactions
    txn = {
        to: alira_address,
        value: 1000000000000000,
    };

    // Sending Transactions
    await signer.sendTransaction(txn)
        .then(txnResponse =>{
            // 1. Got trnhash and getting receipt
            provider.waitForTransaction(txnResponse.hash)
            // 2. u can use the above method or this
            // trxResponse.wait()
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
    
}

// Calling send ethers
sendEther();

   
