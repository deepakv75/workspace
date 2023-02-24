//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

interface AAI{
    function RegisterAirline(string memory code, string memory name, address wallet) external;
    function RegisterCustomer(string memory name, string memory email, address wallet) external;
    function AddFlight(string memory flight_number, string memory airline_code, string memory departure_city, string memory arrival_city, uint256 departure_timestamp, uint256 arrival_timestamp, uint8 cancel_penality_percentage) external;
}

contract Seeder{
    AAI aai;

    constructor(address _aai){
        aai = AAI(_aai);
    }

    function AddAirlineData() public{
        address[3] memory airlines = [0xAb8483F64d9C6d1EcF9b849Ae677dD3315835cb2, 0x4B20993Bc481177ec7E8f571ceCaE8A9e22C02db, 0x78731D3Ca6b7E34aC0F824c42a7cC18A495cabaB];
        aai.RegisterAirline("6E", "Indigo", airlines[0]);
        aai.RegisterAirline("UK", "Vistara", airlines[1]);
        aai.RegisterAirline("AI", "Air India", airlines[2]);
    }

    function AddCustomerData() public{
        address[4] memory customers = [0x617F2E2fD72FD9D5503197092aC168c91465E7f2, 0x17F6AD8Ef982297579C203069C1DbfFE4348c372, 0x5c6B0f7Bf3E7ce046039Bd8FABdfD3f9F5021678, 0x03C6FcED478cBbC9a4FAB34eF9f40767739D1Ff7];
        aai.RegisterCustomer("Deepak Verma", "deepakv75@gmail.com", customers[0]);
        aai.RegisterCustomer("Alena Agarwal", "alena.ventures@gmail.com", customers[1]);
        aai.RegisterCustomer("Rahul Verma", "mrrahulverma@gmail.com", customers[2]);
        aai.RegisterCustomer("Rajni Shukla", "rajni.shukla4714@gmail.com", customers[3]);
    }

    function AddAirline1Data() public{
         aai.AddFlight("6E2716", "6E", "DEL", "BOM", 1676340000, 1676348100, 10);
    }
    function AddAirline2Data() public{
         aai.AddFlight("UK995", "UK", "DEL", "BOM", 1676370000, 1676378100, 4);
    }
    function AddAirline3Data() public{
         aai.AddFlight("AI678", "AI", "DEL", "BOM", 1676365200, 1676373600, 15);
    }

}