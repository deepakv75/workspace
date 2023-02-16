//SPDX-License-Identifier: UNLICENSED

pragma solidity ^0.8.0;
contract RandomNumbers{
    //approach 1
    function random1(uint number) public payable returns(uint){
        return uint(keccak256(abi.encodePacked(block.timestamp,block.difficulty,  
        msg.sender))) % number;
    }

    //approach 2
    function random2(uint players) private view returns(uint){
    return uint(keccak256(abi.encodePacked(block.difficulty, block.timestamp, players)));
    }

    function trying() public payable returns(uint price){
        price = msg.value;
    }
}   