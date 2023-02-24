// SPDX-License-Identifier: MIT
pragma solidity ^0.8.17;

contract Crowdfund {
    // defining our Request struct
    struct Request {
        string description;
        uint256 value;
        address recipient;
        bool complete;
        uint256 approvalCount;
        mapping(address => bool) approvals;
    }

    mapping (uint => Request) requests;

    function createRequest(
        string memory description,
        uint256 value,
        address recipient
    ) public  {
        requests.push(Request({
            description: description,
            value: value,
            recipient: recipient,
            complete: false,
            approvalCount: 0
        }));
 
        // Request(description, value, recipient, false); // alternative syntax to create Request instance - NOT RECOMMENDED!
 
        //requests.push(newRequest);
    }
}