const Migrations = artifacts.require("RPSServer");

module.exports = function (deployer, network, accounts) {
    //deployer.deploy(Migrations, ({from: accounts[2]})) //specify account[2]
    deployer.deploy(Migrations) //this will take accounts[0]
    //deployer.deploy(Migrations, ({from: "0xF59713207AC998C05dEDBea6694D5397fdB4F470"}))
}