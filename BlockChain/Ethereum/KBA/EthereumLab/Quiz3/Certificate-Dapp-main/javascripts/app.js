function connectToMetMask() {
   if (typeof window.ethereum !== 'undefined') {
  // Request user permission to connect
  window.ethereum
    .request({ method: 'eth_requestAccounts' })
    .then(accounts => {
      // Successfully connected to Metamask
      const connectedAddress = accounts[0];
      console.log(`Connected to Metamask with address: ${connectedAddress}`);
    })
    .catch(error => {
      // User denied permission or something went wrong
      console.error('Failed to connect to Metamask:', error);
    });
} else {
  console.error('Metamask is not installed.');
}

}

$(document).ready(function () {

    web3 = new Web3(window.ethereum);
    console.log("Connection Object: ",web3)

    const contractAddress = "0xD88Ee320fC84713432757B5D38be43f5254e93B0";
    const contractAbi = [
        {
            "inputs": [],
            "stateMutability": "nonpayable",
            "type": "constructor"
        },
        {
            "inputs": [
                {
                    "internalType": "string",
                    "name": "",
                    "type": "string"
                }
            ],
            "name": "certificateDetails",
            "outputs": [
                {
                    "internalType": "string",
                    "name": "courseName",
                    "type": "string"
                },
                {
                    "internalType": "string",
                    "name": "candidateName",
                    "type": "string"
                },
                {
                    "internalType": "string",
                    "name": "grade",
                    "type": "string"
                },
                {
                    "internalType": "string",
                    "name": "date",
                    "type": "string"
                }
            ],
            "stateMutability": "view",
            "type": "function"
        },
        {
            "inputs": [
                {
                    "internalType": "string",
                    "name": "_certificateID",
                    "type": "string"
                },
                {
                    "internalType": "string",
                    "name": "_courseName",
                    "type": "string"
                },
                {
                    "internalType": "string",
                    "name": "_candidateName",
                    "type": "string"
                },
                {
                    "internalType": "string",
                    "name": "_grade",
                    "type": "string"
                },
                {
                    "internalType": "string",
                    "name": "_date",
                    "type": "string"
                }
            ],
            "name": "newCertificate",
            "outputs": [],
            "stateMutability": "nonpayable",
            "type": "function"
        }
    ];

    myContract = new web3.eth.Contract(contractAbi, contractAddress);
    console.log("Contract Object: ",myContract)
})
