const { expect } = require("chai");
const { loadFixture } = require("@nomicfoundation/hardhat-network-helpers");

describe("Token contract", function () {
  async function deployAAIFixture() {

    const AAIContract = await ethers.getContractFactory("AAI");
    const [owner, addr1, addr2, addr3] = await ethers.getSigners();
    const AAI = await AAIContract.deploy();
    await AAI.deployed();
   return { AAIContract, AAI, owner, addr1, addr2, addr3 };
  }

  describe("1. Testing Registration of Airline", function () {
    it("1.1 Register Airline Failed If Not AAI", async function () {
      //If anybody except AAI want to register a Airline then it would be reverted
      const { AAI, owner, addr1} = await loadFixture(deployAAIFixture)
      await expect(AAI.connect(addr1).registerAirline(addr1.address, "Indigo", "6E", "INDIGO", "INDIA", "IN")).to.be.revertedWith("Only AAI can perform this task"); 
      
    });

    it("1.2 Register Same Airline Failed ", async function () {
      //If you try to register same airline you will be reverted
      const { AAI, owner, addr1} = await loadFixture(deployAAIFixture);
      await AAI.registerAirline(addr1.address, "Indigo", "6E", "INDIGO", "INDIA", "IN");
      await expect(AAI.registerAirline(addr1.address, "Indigo", "6E", "INDIGO", "INDIA", "IN")).to.be.revertedWith("Already Registered");  
    });

    it("1.3 Register Airline Successfully", async function () {
      const { AAI, owner, addr1, addr2, addr3} = await loadFixture(deployAAIFixture);
    
      // For getting the result from the called function use this "callStatic"
      //txnObj = await AAI.callStatic.registerAirline(addr1.address, "Indigo", "6D", "INDIGO", "INDIA", "IN");
      //console.log(txnObj); 

      await AAI.registerAirline(addr1.address, "Indigo", "6E", "INDIGO", "INDIA", "IN");
      await AAI.registerAirline(addr2.address, "Vistara", "UK", "VISTARA", "INDIA", "IN");
      await AAI.registerAirline(addr3.address, "Air India", "AI", "MAHARAJA", "INDIA", "IN");
      txnObj = await AAI.getAirlines("6E");
      //console.log(txnObj); 
      txnObj = await AAI.getAirlines("UK");
      //console.log(txnObj);
      txnObj = await AAI.getAirlines("AI");
      //console.log(txnObj);
    });

  });
});