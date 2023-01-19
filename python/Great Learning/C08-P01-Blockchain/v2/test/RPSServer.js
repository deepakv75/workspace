const RPSServer = artifacts.require("RPSServer");

/*
 * uncomment accounts to access the test accounts made available by the
 * Ethereum client
 * See docs: https://www.trufflesuite.com/docs/truffle/testing/writing-tests-in-javascript
 */
contract("RPSServer", function (accounts) {
  //Both Change their choices
  it("initiateGame", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.initiateGame(accounts[1], "0x7606e429265409889d451f15f4310fa7a2f571b493efdadf815e414bacd81aa3", ({ from: accounts[0] }));
    //console.log(txobj);
  })
  it("respond", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.respond(accounts[0], "0x7606e429265409889d451f15f4310fa7a2f571b493efdadf815e414bacd81aa3", ({ from: accounts[1] }));
    //console.log(txobj);
  })
  it("addInitiatorChoice", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.addInitiatorChoice(accounts[1], 2, "1234", ({ from: accounts[0] }));
    //console.log(txobj);
  })
  it("addInitiatorChoice", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.addResponderChoice(accounts[0], 2, "1234", ({ from: accounts[1] }));
    //console.log(txobj);
  })
  it("getInitiatorResult when both changed their choices", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.getInitiatorResult(accounts[1], ({ from: accounts[0] }));
    txobj[1] = txobj[1].toString();
    console.log(txobj);
  })

  // Initiator changed his choice 
  it("initiateGame", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.initiateGame(accounts[1], "0x7606e429265409889d451f15f4310fa7a2f571b493efdadf815e414bacd81aa3", ({ from: accounts[0] }));
    //console.log(txobj);
  })
  it("respond", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.respond(accounts[0], "0x7606e429265409889d451f15f4310fa7a2f571b493efdadf815e414bacd81aa3", ({ from: accounts[1] }));
    //console.log(txobj);
  })
  it("addInitiatorChoice", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.addInitiatorChoice(accounts[1], 2, "1234", ({ from: accounts[0] }));
    //console.log(txobj);
  })
  it("addInitiatorChoice", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.addResponderChoice(accounts[0], 1, "1234", ({ from: accounts[1] }));
    //console.log(txobj);
  })
  it("getInitiatorResult when Initiator changed his choice", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.getInitiatorResult(accounts[1], ({ from: accounts[0] }));
    txobj[1] = txobj[1].toString();
    console.log(txobj);
  })

  // Responder changed his choice 
  it("initiateGame", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.initiateGame(accounts[1], "0x7606e429265409889d451f15f4310fa7a2f571b493efdadf815e414bacd81aa3", ({ from: accounts[0] }));
    //console.log(txobj);
  })
  it("respond", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.respond(accounts[0], "0x7606e429265409889d451f15f4310fa7a2f571b493efdadf815e414bacd81aa3", ({ from: accounts[1] }));
    //console.log(txobj);
  })
  it("addInitiatorChoice", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.addInitiatorChoice(accounts[1], 1, "1234", ({ from: accounts[0] }));
    //console.log(txobj);
  })
  it("addInitiatorChoice", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.addResponderChoice(accounts[0], 2, "1234", ({ from: accounts[1] }));
    //console.log(txobj);
  })
  it("getResponderResult when Responder changed his choice", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.getResponderResult(accounts[0], ({ from: accounts[1] }));
    txobj[1] = txobj[1].toString();
    console.log(txobj);
  })

  // Both choose same  
  it("initiateGame", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.initiateGame(accounts[1], "0x7606e429265409889d451f15f4310fa7a2f571b493efdadf815e414bacd81aa3", ({ from: accounts[0] }));
    //console.log(txobj);
  })
  it("respond", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.respond(accounts[0], "0x7606e429265409889d451f15f4310fa7a2f571b493efdadf815e414bacd81aa3", ({ from: accounts[1] }));
    //console.log(txobj);
  })
  it("addInitiatorChoice", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.addInitiatorChoice(accounts[1], 1, "1234", ({ from: accounts[0] }));
    //console.log(txobj);
  })
  it("addInitiatorChoice", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.addResponderChoice(accounts[0], 1, "1234", ({ from: accounts[1] }));
    //console.log(txobj);
  })
  it("getResponderResult when both choose same", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.getResponderResult(accounts[0], ({ from: accounts[1] }));
    txobj[1] = txobj[1].toString();
    console.log(txobj);
  })

  // Initiator choose 'Rock' and Responder choose 'Paper'  
  it("initiateGame", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.initiateGame(accounts[1], "0x7606e429265409889d451f15f4310fa7a2f571b493efdadf815e414bacd81aa3", ({ from: accounts[0] }));
    //console.log(txobj);
  })
  it("respond", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.respond(accounts[0], "0xd6f9c5a469fb620a2cb0b391be9ac1375e6c86a327ae31ce567a8ae856af8f61", ({ from: accounts[1] }));
    //console.log(txobj);
  })
  it("addInitiatorChoice", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.addInitiatorChoice(accounts[1], 1, "1234", ({ from: accounts[0] }));
    //console.log(txobj);
  })
  it("addInitiatorChoice", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.addResponderChoice(accounts[0], 2, "1234", ({ from: accounts[1] }));
    //console.log(txobj);
  })
  it("getResponderResult Initiator choose 'Rock' and Responder choose 'Paper'", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.getResponderResult(accounts[0], ({ from: accounts[1] }));
    txobj[1] = txobj[1].toString();
    console.log(txobj);
  })
  
  // Initiator choose 'Paper' and Responder choose 'Rock'  
  it("initiateGame", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.initiateGame(accounts[1], "0xd6f9c5a469fb620a2cb0b391be9ac1375e6c86a327ae31ce567a8ae856af8f61", ({ from: accounts[0] }));
    //console.log(txobj);
  })
  it("respond", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.respond(accounts[0], "0x7606e429265409889d451f15f4310fa7a2f571b493efdadf815e414bacd81aa3", ({ from: accounts[1] }));
    //console.log(txobj);
  })
  it("addInitiatorChoice", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.addInitiatorChoice(accounts[1], 2, "1234", ({ from: accounts[0] }));
    //console.log(txobj);
  })
  it("addInitiatorChoice", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.addResponderChoice(accounts[0], 1, "1234", ({ from: accounts[1] }));
    //console.log(txobj);
  })
  it("getResponderResult Initiator choose 'Paper' and Responder choose 'Rock'", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.getResponderResult(accounts[0], ({ from: accounts[1] }));
    txobj[1] = txobj[1].toString();
    console.log(txobj);
  })

  // Initiator choose 'Paper' and Responder choose 'Scissor'  
  it("initiateGame", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.initiateGame(accounts[1], "0xd6f9c5a469fb620a2cb0b391be9ac1375e6c86a327ae31ce567a8ae856af8f61", ({ from: accounts[0] }));
    //console.log(txobj);
  })
  it("respond", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.respond(accounts[0], "0x07bc9266a4f005531dd011ccf2907c6b72093e82461a8bbebbb5425512ecaa91", ({ from: accounts[1] }));
    //console.log(txobj);
  })
  it("addInitiatorChoice", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.addInitiatorChoice(accounts[1], 2, "1234", ({ from: accounts[0] }));
    //console.log(txobj);
  })
  it("addInitiatorChoice", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.addResponderChoice(accounts[0], 3, "1234", ({ from: accounts[1] }));
    //console.log(txobj);
  })
  it("getResponderResult Initiator choose 'Paper' and Responder choose 'Scissor'", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.getResponderResult(accounts[0], ({ from: accounts[1] }));
    txobj[1] = txobj[1].toString();
    console.log(txobj);
  })

  // Initiator choose 'Scissors' and Responder choose 'Paper'  
  it("initiateGame", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.initiateGame(accounts[1], "0x07bc9266a4f005531dd011ccf2907c6b72093e82461a8bbebbb5425512ecaa91", ({ from: accounts[0] }));
    //console.log(txobj);
  })
  it("respond", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.respond(accounts[0], "0xd6f9c5a469fb620a2cb0b391be9ac1375e6c86a327ae31ce567a8ae856af8f61", ({ from: accounts[1] }));
    //console.log(txobj);
  })
  it("addInitiatorChoice", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.addInitiatorChoice(accounts[1], 3, "1234", ({ from: accounts[0] }));
    //console.log(txobj);
  })
  it("addInitiatorChoice", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.addResponderChoice(accounts[0], 2, "1234", ({ from: accounts[1] }));
    //console.log(txobj);
  })
  it("getResponderResult Initiator choose 'Scissors' and Responder choose 'Paper'", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.getResponderResult(accounts[0], ({ from: accounts[1] }));
    txobj[1] = txobj[1].toString();
    console.log(txobj);
  })

  // Initiator choose 'Scissors' and Responder choose 'Rock'  
  it("initiateGame", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.initiateGame(accounts[1], "0x07bc9266a4f005531dd011ccf2907c6b72093e82461a8bbebbb5425512ecaa91", ({ from: accounts[0] }));
    //console.log(txobj);
  })
  it("respond", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.respond(accounts[0], "0x7606e429265409889d451f15f4310fa7a2f571b493efdadf815e414bacd81aa3", ({ from: accounts[1] }));
    //console.log(txobj);
  })
  it("addInitiatorChoice", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.addInitiatorChoice(accounts[1], 3, "1234", ({ from: accounts[0] }));
    //console.log(txobj);
  })
  it("addInitiatorChoice", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.addResponderChoice(accounts[0], 1, "1234", ({ from: accounts[1] }));
    //console.log(txobj);
  })
  it("getResponderResult Initiator choose 'Scissors' and Responder choose 'Rock'", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.getResponderResult(accounts[0], ({ from: accounts[1] }));
    txobj[1] = txobj[1].toString();
    console.log(txobj);
  })
  
  // Initiator choose 'Rock' and Responder choose 'Scissors'  
  it("initiateGame", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.initiateGame(accounts[1], "0x7606e429265409889d451f15f4310fa7a2f571b493efdadf815e414bacd81aa3", ({ from: accounts[0] }));
    //console.log(txobj);
  })
  it("respond", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.respond(accounts[0], "0x07bc9266a4f005531dd011ccf2907c6b72093e82461a8bbebbb5425512ecaa91", ({ from: accounts[1] }));
    //console.log(txobj);
  })
  it("addInitiatorChoice", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.addInitiatorChoice(accounts[1], 1, "1234", ({ from: accounts[0] }));
    //console.log(txobj);
  })
  it("addInitiatorChoice", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.addResponderChoice(accounts[0], 3, "1234", ({ from: accounts[1] }));
    //console.log(txobj);
  })
  it("getResponderResult Initiator choose 'Rock' and Responder choose 'Scissors'", async function () {
    instance = await RPSServer.deployed();
    txobj = await instance.getResponderResult(accounts[0], ({ from: accounts[1] }));
    txobj[1] = txobj[1].toString();
    console.log(txobj);
  })
});
