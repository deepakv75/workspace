//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

contract AAI{
    address owner;
    string public name;

    constructor(){
        owner = msg.sender;
    }

    modifier isAAI() {
        require(owner==tx.origin || owner==msg.sender, "you are not aai");
        _;
    }
    
    function setName(string memory _name) public isAAI{
        name=_name;
    }

    function getName() public view returns(string memory){
        return name;
    }
}