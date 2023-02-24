//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

interface AAI {
    enum FlightStatus {
        ONTIME,
        DELAYED,
        CANCELED
    }

    function registerAirline(
        string memory code,
        string memory name,
        address payable wallet
    ) external;

   function addFlight(
        string memory number,
        string memory departure_city,
        string memory arrival_city,
        string memory departure_time,
        string memory arrival_time,
        uint256 delay_in_mins,
        uint256 duration_in_mins,
        uint256 total_seats,
        uint256 seat_price_in_eth,
        FlightStatus status
    ) external;
}

contract seeder {

    AAI aaiObj;

    constructor(address AAI_address){
        aaiObj = AAI(AAI_address);
        _addAirlines();
    }

    function _addAirlines() private  {
        aaiObj.registerAirline(
            "6E",
            "Indigo",
            payable(0xAb8483F64d9C6d1EcF9b849Ae677dD3315835cb2)
        );
        aaiObj.registerAirline(
            "UK",
            "Vistara",
            payable(0x4B20993Bc481177ec7E8f571ceCaE8A9e22C02db)
        );
        aaiObj.registerAirline(
            "AI",
            "Air India",
            payable(0x78731D3Ca6b7E34aC0F824c42a7cC18A495cabaB)
        );
    }

    function _addFlights() private {
        aaiObj.addFlight("6E2716", "DEL", "BOM", "2023-02-14T02:00:00+00:00", "2023-02-14T04:15:00+00:00", 0, 135, 180, 2, AAI.FlightStatus.ONTIME);
        aaiObj.addFlight("6E2716", "DEL", "BOM", "2023-02-14T02:00:00+00:00", "2023-02-14T04:15:00+00:00", 0, 135, 180, 2, AAI.FlightStatus.ONTIME);
        aaiObj.addFlight("6E2716", "DEL", "BOM", "2023-02-14T02:00:00+00:00", "2023-02-14T04:15:00+00:00", 0, 135, 180, 2, AAI.FlightStatus.ONTIME);
    }


}