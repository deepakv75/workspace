const { expect } = require("chai");
const { loadFixture } = require("@nomicfoundation/hardhat-network-helpers");

describe("AAI contract", function () {
  async function deployAAIFixture() {

    const AAIContract = await ethers.getContractFactory("AAI");
    const [owner, addr1, addr2, addr3, addr4, addr5] = await ethers.getSigners();
    const AAI = await AAIContract.deploy();
    await AAI.deployed();
    return { AAIContract, AAI, owner, addr1, addr2, addr3, addr4, addr5 };
  }

  describe("1. Testing Registration of Airline", function () {
    it("1.1 Register Airline Failed If Not AAI", async function () {
      //If anybody except AAI want to register a Airline then it would be reverted
      const { AAI, owner, addr1 } = await loadFixture(deployAAIFixture)
      await expect(AAI.connect(addr1).RegisterAirline("6E", "INDIGO", addr1.address)).to.be.revertedWith("AAI can only perform this task");

    });

    it("1.2 Register Same Airline Failed ", async function () {
      //If you try to register same airline you will be reverted
      const { AAI, owner, addr1 } = await loadFixture(deployAAIFixture);
      await AAI.RegisterAirline("6E", "INDIGO", addr1.address);
      await expect(AAI.RegisterAirline("6E", "INDIGO", addr1.address)).to.be.revertedWith("Airline Already Registered");
    });

    it("1.3 Register Airline Successfully", async function () {
      const { AAI, owner, addr1, addr2, addr3 } = await loadFixture(deployAAIFixture);

      // For getting the result from the called function use this "callStatic"
      //txnObj = await AAI.callStatic.registerAirline(addr1.address, "Indigo", "6D", "INDIGO", "INDIA", "IN");
      //console.log(txnObj); 

      tx = await AAI.RegisterAirline("6E", "Indigo", addr1.address);
      receipt = await tx.wait();
      console.log(receipt.events[0].args);
      tx = await AAI.RegisterAirline("UK", "Vistara", addr2.address);
      receipt = await tx.wait();
      console.log(receipt.events[0].args);
      tx = await AAI.RegisterAirline("AI", "Air India", addr3.address);
      receipt = await tx.wait();
      console.log(receipt.events[0].args);
      
    });

  });
});