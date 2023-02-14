// SPDX-License-Identifier: MIT
pragma solidity ^0.8.17;

contract Try {
    address owner;
    string private fullname;

    event NameSetSuccess(string message, string name);
    event ContractDeployDone(string message);
    event OwnerSetSuccess(string meesage);

    constructor() {
        owner = msg.sender;
        emit ContractDeployDone("Contract Successfully Deployed");
        emit OwnerSetSuccess("Owner Set Successfully");
    }

    modifier isOwner {
        require(msg.sender == owner, "Only owner can make changes");
        _;
        
    }

    function getName()  public view returns (string memory) {
        return fullname;
    }

    function setName(string memory name) public isOwner {
        fullname = name;
        emit NameSetSuccess("Done", fullname);
    }

}