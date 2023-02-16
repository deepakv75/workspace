pragma solidity ^0.8.15;

// SPDX-License-Identifier: MIT

contract Counter {
    uint public count;
    
    function increment() external payable{
        count += 1;
    }
}