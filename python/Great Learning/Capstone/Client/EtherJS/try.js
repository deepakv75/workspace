const ethers = require("ethers");

const url = "http://localhost:8545";

const provider = new ethers.providers.JsonRpcProvider(url);

const signer0 = provider.getSigner();

console.log(signer0)