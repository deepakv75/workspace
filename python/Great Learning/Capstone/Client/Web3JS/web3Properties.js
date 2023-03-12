const Web3 = require('web3');

// Connecting the RPC-Provider
const web3 = new Web3("http://localhost:8545"); 

some = async() => {

    console.log("Default Account: " + web3.eth.defaultAccount);
    console.log("Default Block: " + web3.eth.defaultBlock);
    console.log("Default HardFork: " + web3.eth.defaultHardfork);
    console.log("Default Chain: " + web3.eth.defaultChain);
    console.log("Default Common: " + web3.eth.defaultCommon);
    console.log("TransactionBlockTimeout: " + web3.eth.transactionBlockTimeout);
    console.log("BlockHeadTimeout: " + web3.eth.blockHeaderTimeout);
    console.log("TransactionConfirmationBlocks: " + web3.eth.transactionConfirmationBlocks);
    console.log("TransactionPullingTimeout: " + web3.eth.transactionPollingTimeout);
    console.log("TransactionPullingInterval: " + web3.eth.transactionPollingInterval);
    console.log("HandleRevert: " + web3.eth.handlRevert);
    console.log("MaxListenerWarningThreshold: " + web3.eth.maxListenersWarningThreshold);
    web3.eth.isSyncing()
        .then((res) => console.log("isSyncing: "+res));
    web3.eth.getCoinbase()
        .then((res) => console.log("GetCoinBase: "+res));
    web3.eth.isMining()
        .then((res) => console.log("isMining: "+res));
    web3.eth.getHashrate()
        .then((res) => console.log("GetHashRate: "+res));
    web3.eth.getGasPrice()
        .then((res) => console.log("GetGasPrice: "+res));
    web3.eth.getBlockNumber()
        .then((res) => console.log("GetBlockNumber: "+res));
    web3.eth.getBalance('0x6a6610EB4559f72448B1d6def89ceDead5b1974a')
        .then((res) => console.log("GetBalance: "+res));
    web3.eth.getChainId()
        .then((res) => console.log("GetChainID: "+res));
    web3.eth.getNodeInfo()
        .then((res) => console.log("GetNodeInfo: "+res));
    web3.eth.getAccounts()
    .then((res) => console.log("GetAccounts: "+res));
    
}

some()