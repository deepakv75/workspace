//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

contract AAI{

    uint AirlineCounter=0; //PK
    struct Airline{
        string code;
        string name;
        address wallet;
    }

    mapping(uint => Airline) public Airlines; //This is main storage

    function registerAirline(string memory code, string memory name, address wallet) public {
        require(getAirlineIDByCode(code) == uint(0), "Airline already exists");
        AirlineCounter++;
        Airlines[AirlineCounter].code = code;
        Airlines[AirlineCounter].name =  name;
        Airlines[AirlineCounter].wallet =  wallet;


    }
    function getAirline() public view returns(Airline memory){
        uint airline_id = getAirlineIDByAddr(msg.sender);
        return Airlines[airline_id];

    }

    function getAirlineIDByCode(string memory code) public view returns (uint airline_id){
        for(uint i=1; i<=AirlineCounter; i++){
            if(keccak256(bytes(Airlines[i].code)) == keccak256(bytes(code)))
                return i;
        }
    }

    function getAirlineIDByAddr(address wallet) public view returns (uint airline_id){
        for(uint i=1; i<=AirlineCounter; i++){
            if(Airlines[i].wallet == wallet)
                return i;
        }
    }

}