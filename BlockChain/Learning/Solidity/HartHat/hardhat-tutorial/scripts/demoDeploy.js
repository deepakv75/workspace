const hre = require("hardhat");
async function main() {
    const [signer] = await hre.ethers.getSigners();
    console.log(await signer.getBalance());
// Almost all of the functions we mark async await because in blockchain,
// we have to wait for the contract to deploy, the transaction to be processed, etc.
}
// Recommend this pattern to be able to use async/await everywhere
// and properly handle errors.
main()
  .then(() => process.exit(0))
  .catch((error) => {
    console.error(error);
    process.exit(1);
});