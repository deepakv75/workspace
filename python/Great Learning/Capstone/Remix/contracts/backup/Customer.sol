//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

contract Customer{

    string name; // 'Deepak Verma'
    string email; // 'deepakv75@gmail.com'
    address wallet; // stores the address of the customer
    uint32[] Tickets; // stores all the tickets of the customer

    event CustomerCreated(string name, string email);

    constructor(string memory _name, string memory _email, address _wallet){
        name = _name;
        email = _email;
        wallet = _wallet;
        emit CustomerCreated(name, email);
    }

    function getWallet() public view returns (address){
        return wallet;
    }

}