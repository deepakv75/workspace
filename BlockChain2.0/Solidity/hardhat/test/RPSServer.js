const { expect } = require("chai");

describe("RPSServer contract", function () {
  it("Both changed their choices", async function () {
    const [addr1, addr2] = await ethers.getSigners();
    const RPSServer = await ethers.getContractFactory("RPSServer");
    const hardhatRPSServer = await RPSServer.deploy();
    txnObj = await hardhatRPSServer.connect(addr1).initiateGame(addr2.address, "0x7606e429265409889d451f15f4310fa7a2f571b493efdadf815e414bacd81aa3");
    txnObj = await hardhatRPSServer.connect(addr2).respond(addr1.address, "0x7606e429265409889d451f15f4310fa7a2f571b493efdadf815e414bacd81aa3");
    tnxObj = await hardhatRPSServer.connect(addr1).addInitiatorChoice(addr2.address, 2, "1234");
    tnxObj = await hardhatRPSServer.connect(addr2).addResponderChoice(addr1.address, 2, "1234");
    tnxObj = await hardhatRPSServer.connect(addr1).getInitiatorResult(addr2.address);
    console.log(tnxObj);
  });
});