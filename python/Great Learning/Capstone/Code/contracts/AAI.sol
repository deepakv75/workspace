//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

contract AAI {
    //AAI (Aviation Authority of India) address and Event
    address private owner;
    event ContractDeployed(string message);

    // Airlines Event, Enum, Struct and Mapping
    enum AirlineStatus {
        ACTIVE,
        DEACTIVED
    }
    event AirlineRegister(uint id, string iata_code, string name);

    struct Airline {
        uint id;
        string name; //Indigo
        string iata_code; //6E
        string callsign; //INDIAN
        AirlineStatus status; //ACTIVE
        string country_name; //India
        string country_iso2; //IN
        address payable wallet; //airline wallet address
    }

    string[] AirlineIndex; //for calcuating the count of airline registered
    mapping(string => Airline) private Airlines; //Master data of all registered Airlines

    // Customer Event, Enum, Struct and Mapping
    enum CustomerStatus {
        ACTIVE,
        DEACTIVED
    }
    event CustomerRegister(uint id, string name, string email);

    struct Customer {
        uint id;
        string name; //Deepak Verma
        string email; //deepakv75@gmail.com
        uint mobile; //9810161638
        CustomerStatus status; //ACTIVE
        string country_name; //India
        address payable wallet; //airline wallet address
    }

    string[] CustomerIndex; //for calcuating the count of customer registered
    mapping(string => Customer) private Customers; //Master data of all registered Customers

    //AAI Constructor
    constructor() {
        owner = msg.sender; // Setting AAI address as owner address
        emit ContractDeployed("AAI Contract Deploy Successfully");
    }

    modifier isOwner() {
        require(msg.sender == owner, "Only AAI can perform this task");
        _;
    }

    //Airline Functions
    function registerAirline(
        address payable wallet,
        string memory name,
        string memory iata_code,
        string memory callsign,
        string memory country_name,
        string memory country_iso2
    ) public isOwner returns (uint) {
        require(
            keccak256(abi.encodePacked(Airlines[iata_code].iata_code)) !=
                keccak256(abi.encodePacked(iata_code)),
            "Already Registered"
        );
        uint registeration_id = AirlineIndex.length + 1;
        Airlines[iata_code] = Airline({
            id: registeration_id,
            name: name,
            iata_code: iata_code,
            status: AirlineStatus.ACTIVE,
            callsign: callsign,
            country_name: country_name,
            country_iso2: country_iso2,
            wallet: wallet
        });
        AirlineIndex.push(iata_code);
        emit AirlineRegister(registeration_id, iata_code, name);
        return AirlineIndex.length;
    }

    function getAirlines(
        string memory iata_code
    ) public view returns (Airline memory) {
        return Airlines[iata_code];
    }

    //Customer Functions
    function registerCustomer(
        address payable wallet,
        string memory name,
        string memory email,
        uint mobile,
        string memory country_name
    ) public isOwner returns (uint) {
        require(
            keccak256(abi.encodePacked(Airlines[email].iata_code)) !=
                keccak256(abi.encodePacked(email)),
            "Already Registered"
        );
        uint registeration_id = CustomerIndex.length + 1;
        Customers[email] = Customer({
            id: registeration_id,
            name: name,
            email: email,
            mobile: mobile,
            status : CustomerStatus.ACTIVE,
            country_name: country_name,
            wallet: wallet
        });
        CustomerIndex.push(email);
        emit CustomerRegister(registeration_id, name, email);
        return CustomerIndex.length;
    }

    function getCustomers(
        string memory email
    ) public view returns (Customer memory) {
        return Customers[email];
    }
}
