// SPDX-License-Identifier: MIT

pragma solidity 0.8.18;

contract AirlineAuthority {

    function rand() public view  returns(uint256){
        return block.prevrandao;
    }

}