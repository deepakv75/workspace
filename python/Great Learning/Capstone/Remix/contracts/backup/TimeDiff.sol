//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

contract TimeDiff{

    
    
    function getMore2Hour() public pure returns(uint total_hours, bool status)
    {
        uint current_time = 1676342137; // 14 February 2023 02:00:00
        uint departure_time = 1676340000; // 14 February 2023 05:00:00
        //uint current_time =1676346600; // 14 February 2023 03:50:00
        total_hours = (departure_time - current_time) / 60 / 60;
        status = ((departure_time - current_time) >=2 hours);
    }

    function getLess2Hour() public pure returns(uint total_hours, bool status)
    {
        //uint current_time = 1676340000; // 14 February 2023 02:00:00
        uint departure_time = 1676350800; // 14 February 2023 05:00:00
        uint current_time =1676346600; // 14 February 2023 03:50:00
        total_hours = (departure_time - current_time) / 60 / 60;
        status = ((departure_time - current_time) >=2 hours);
    }

}