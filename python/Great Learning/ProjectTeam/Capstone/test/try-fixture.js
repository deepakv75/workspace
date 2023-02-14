const { expect } = require("chai");
const { loadFixture } = require("@nomicfoundation/hardhat-network-helpers");


describe("Try contract", function () {
   
    async function deployTryFixture() {
      
      const TryContract = await ethers.getContractFactory("Try");
      const [owner, addr1, addr2, add3] = await ethers.getSigners();
  
      const Try = await TryContract.deploy();
  
      await Try.deployed();

      return { TryContract, Try, owner, addr1, addr2, add3 };
    }


describe("Setting Airline Nmae", function () {

  it("Try set the name Failed when you are not a owner", async function() {
    const { Try, owner, addr1 } = await loadFixture(deployTryFixture);
    await expect(Try.connect(addr1).setName('Deepak')).to.be.revertedWith("Only owner can make changes");
    //console.log(tnxObj);
  });

  it("Setting the name", async function() {
    const { Try, owner, addr1 } = await loadFixture(deployTryFixture);
    tnxObj= await Try.setName('Deepak');
    //console.log(tnxObj);
  });

  it("Getting the name", async function() {
    const { Try, owner, addr1 } = await loadFixture(deployTryFixture);
    tnxObj= await Try.setName('Deepak Verma');
    tnxObj= await Try.getName();
    console.log(tnxObj);
  });
  
});

});