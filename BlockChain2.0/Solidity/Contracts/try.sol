// SPDX-License-Identifier: GPL-3.0

pragma solidity >=0.8.2 <0.9.0;

/**
 * @title Storage
 * @dev Store & retrieve value in a variable
 * @custom:dev-run-script ./scripts/deploy_with_ethers.ts
 */
contract Storage {

    uint cust_no = 0;
    struct Customer{
        uint customer_no;
        address customer_address;
        mapping(uint => uint) ticket_no;
        }

    
    mapping

    function createCustomer() public {
       
        cust_no+=1;
        Customer memory r =  Customer({
            customer_no : cust_no,
            customer_address : msg.sender
        });
    }

    
    function retrieve() public view returns (uint256){
     
    }

    
}