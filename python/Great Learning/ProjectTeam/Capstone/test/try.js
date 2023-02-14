const { expect } = require("chai");

describe("Setting Airline Nmae", function () {

  it("Try set the name Failed when you are not a owner", async function() {
    const [owner, addr1] = await ethers.getSigners();
    const TryContract = await ethers.getContractFactory("Try");
    const Try = await TryContract.deploy(); //contract object
    await expect(Try.connect(addr1).setName('Deepak')).to.be.revertedWith("Only owner can make changes");
    //console.log(tnxObj);
  });

  it("Setting the name", async function() {
    const [owner, addr1] = await ethers.getSigners();
    const TryContract = await ethers.getContractFactory("Try");
    const Try = await TryContract.deploy(); //contract object
    // this is for the output in case of non-view functions
    tnxObj = await Try.setName('Deepak');
    receipt = await tnxObj.wait(); 
    console.log(receipt.events[0].args);
  });

  it("Getting the name", async function() {
    const [owner, addr1] = await ethers.getSigners();
    const TryContract = await ethers.getContractFactory("Try");
    const Try = await TryContract.deploy(); //contract object
    tnxObj= await Try.setName('Deepak Verma');
    tnxObj= await Try.getName();
    console.log(tnxObj);
  });
  
});

