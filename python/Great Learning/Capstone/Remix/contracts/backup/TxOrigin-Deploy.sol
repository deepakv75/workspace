//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

interface AAI{
    function setName(string memory) external;
    function getName() external returns(string memory);
}

contract Deployment{ 

        address aaiContract;

        function setAAIAddress(address aai) public {
            aaiContract=aai;
        }

        function set() public {
            AAI a = AAI(aaiContract);
            a.setName("deepak");
        }

        function get() public returns(string memory){
            AAI a = AAI(aaiContract);
            return a.getName();
        }


}