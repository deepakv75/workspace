const ethers = require("ethers");

const url = "http://localhost:8545";

const provider = new ethers.providers.JsonRpcProvider(url);
console.log(provider.connection)
provider.getNetwork().then(data=>console.log(data))
//provider.getBalance('0xd4d165dec45406fc15e1e5692545f2af9760eb45').then(data=>console.log(data));
const signer = provider.getSigner('0x6a6610eb4559f72448b1d6def89cedead5b1974a');
signer.getBalance().then(data=>console.log(ethers.utils.formatEther(data)));
signer.unlock('123456').then(data=>console.log(data));
tx = {
    from: '0x6a6610eb4559f72448b1d6def89cedead5b1974a',
    to: '0x8012ebdff2c54324c608d73a8e8bb16d9c263b4c',
    value: 1000000000000000,
}
signer.sendTransaction(tx).then(data=>console.log(data));