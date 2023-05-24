Link to video - https://youtu.be/bPOOvyVpI9U

First deploy the logic contract (MyContract). Then deploy the Proxy contract. In the arguments for Proxy contract's constructor, send the calldata and address of MyContract. To compute the calldata, run this in the remix console -

web3.utils.sha3('initialize()').substr(0, 10)
If the initialization function is different for your contract, change the initialize() to your contract's function name.