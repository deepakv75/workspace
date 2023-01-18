const certi = artifacts.require("certi");

/*
 * uncomment accounts to access the test accounts made available by the
 * Ethereum client
 * See docs: https://www.trufflesuite.com/docs/truffle/testing/writing-tests-in-javascript
 */
contract("certi", function (accounts) {
  it("should assert true", async function () {
    await certi.deployed();
    return assert.isTrue(true);
  });
  it("issurance of new certificate", async function () {
    instance = await certi.deployed();
    txobj = await instance.newCertificate("KBA123", "Ethereum Bootcamp", "Deepak", "S", "09-07-2002", ({ from: accounts[0] }));
    console.log(txobj);
  })
  it("Getting Details", async function () {
    data = await instance.certificateDetails("KBA123");
    console.log(data);
    assert.equal(data.candidateName, "Deepak");
  })
  it("issurance of new certificate", async function () {
    instance = await certi.deployed();
    txobj = await instance.newCertificate("KBA123", "Ethereum Bootcamp", "Deepak", "S", "09-07-2002",({from : accounts[0]}));
    console.log(txobj);
    console.log(accounts);
  })
  it("issurance of new certificate with different account", async function () {
    instance = await certi.deployed();
    console.log(accounts[1]);
    txobj = await instance.newCertificate("KBA123", "Ethereum Bootcamp", "Deepak", "S", "09-07-2002", ({ from: accounts[1] }));
    console.log(txobj);
    
  })
  
});
