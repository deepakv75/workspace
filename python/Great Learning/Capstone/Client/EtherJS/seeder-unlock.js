const ethers = require("ethers");
const fs = require('fs/promises');

// Connecting the RPC-Provider
const provider = new ethers.providers.JsonRpcProvider("http://localhost:8545");
console.log(provider.connection);

// AAI Addresss
aai_address = ethers.utils.getAddress('0x6a6610EB4559f72448B1d6def89ceDead5b1974a')
// Airline Address
indigo_address = ethers.utils.getAddress('0x8012EBdff2C54324c608D73a8E8bB16d9c263b4C')
vistara_address = ethers.utils.getAddress('0xc23C267E6AfA4ceBfd703AE87d2Ee0fB128c0EEf')
ai_address = ethers.utils.getAddress('0x15BCC9cEeeF977aa31ebd9d6b5eB7Eef995FdD71')
// Customer Address
deepak_address = ethers.utils.getAddress('0x10297c8905B4c3762385dD2CBa6810856521235a')
alira_address = ethers.utils.getAddress('0x471042971FD441D75CAfA3Dd30a94d864df08229')
sudershan_address = ethers.utils.getAddress('0x2e557763A6Ca560307De1820c1bCCE6d9E5abA72')
srimathi_address = ethers.utils.getAddress('0x8404F1A6654fa8C567a2138d2Ce0234f90277683')
abhinay_address = ethers.utils.getAddress('0x7706b51CF2f7d2Cf43b3844838d26473a9Bc785A')
jipsy_address = ethers.utils.getAddress('0xD4D165dEC45406FC15e1E5692545F2aF9760eb45')
// AAI Contract Addres
contract_address = ethers.utils.getAddress('0x91f709007754a188b2Ef4c1ED6C1c701C3ce8020')

seeder = async() => {

    // Load the UTC file
    var abi;
    await fs.readFile("AAI.abi")
        .then((data) =>{
            abi = JSON.parse(data);
        })
        .catch((err) => {
            console.log(err);
        })
    
    // Load the contract
    const aai_contract = new ethers.Contract(contract_address, abi, provider);
    
    // Event and Listner configure
    /* 
    aai_contract.once('AirlineRegistered', (airline_id, code, name) => {
        console.log("AirlineRegistered("+airline_id+",'"+code+"','"+name+"')");
    })
    */

    // Unlock AAI account for send transaction
    const aai = await provider.getSigner(aai_address);
    await aai.unlock('123456').then(res=>console.log(res));
    // Register Airline

    // Indigo Registration
    await aai_contract.connect(aai).RegisterAirline("6E", "Indigo", indigo_address)
        .then(txnResponse =>{
            // Waiting for the receipt
            txnResponse.wait()
                .then((txnReceipt) => {
                    data=txnReceipt.events[0].args;
                    console.log("AirlineRegistered("+data['airline_id']+",'"+data['code']+"','"+data['name']+"')");
                    //console.log(txnReceipt.events[0].args);
                  })
                .catch((err)=>{
                    console.log(err);
                })
        })
        .catch((err)=>{
            console.log(JSON.parse(err.error.body).error.message)
        })

    // Vistara Registration
    await aai_contract.connect(aai).RegisterAirline("UK", "Vistara", vistara_address)
        .then(txnResponse =>{
            // Waiting for the receipt
            txnResponse.wait()
                .then((txnReceipt) => {
                    data=txnReceipt.events[0].args;
                    console.log("AirlineRegistered("+data['airline_id']+",'"+data['code']+"','"+data['name']+"')");
                    //console.log(txnReceipt.events[0].args);
                })
                .catch((err)=>{
                    console.log(err);
                })
        })
        .catch((err)=>{
            console.log(JSON.parse(err.error.body).error.message)
        })

    // Vistara Registration
    await aai_contract.connect(aai).RegisterAirline("UK", "Vistara", vistara_address)
        .then(txnResponse =>{
            // Waiting for the receipt
            txnResponse.wait()
                .then((txnReceipt) => {
                    data=txnReceipt.events[0].args;
                    console.log("AirlineRegistered("+data['airline_id']+",'"+data['code']+"','"+data['name']+"')");
                    //console.log(txnReceipt.events[0].args);
                })
                .catch((err)=>{
                    console.log(err);
                })
        })
        .catch((err)=>{
            console.log(JSON.parse(err.error.body).error.message)
        })

    // Air India Registration
    await aai_contract.connect(aai).RegisterAirline("AI", "Air India", ai_address)
        .then(txnResponse =>{
            // Waiting for the receipt
            txnResponse.wait()
                .then((txnReceipt) => {
                    data=txnReceipt.events[0].args;
                    console.log("AirlineRegistered("+data['airline_id']+",'"+data['code']+"','"+data['name']+"')");
                    //console.log(txnReceipt.events[0].args);
                })
                .catch((err)=>{
                    console.log(err);
                })
        })
        .catch((err)=>{
            console.log(JSON.parse(err.error.body).error.message)
        })
    
    // Add Flight Route, Flights and Flight Seats
    
    // Unlock Indigo account for send transaction
    const indigo = await provider.getSigner(indigo_address);
    await indigo.unlock('123456').then(res=>console.log(res));

    // Add Indigo Flight Details
    // Flight Route
    await aai_contract.connect(indigo).AddFlightRoute("6E2716", "DEL", "BOM", "02:00:00", "04:15:00",10, 5)
        .then(txnResponse =>{
            // Waiting for the receipt
            txnResponse.wait()
                .then((txnReceipt) => {
                    data=txnReceipt.events[0].args;
                    console.log("FlightRouteAdded("+data['flight_route_id']+",'"+data['number']+"','"+data['airline_code']+"','"+data['departure_city']+"','"+data['arrival_city']+"')");
                    //console.log(txnReceipt.events[0].args);
                })
                .catch((err)=>{
                    console.log(err);
                })
        })
        .catch((err)=>{
            console.log(JSON.parse(err.error.body).error.message)
        })
    // Flight
    await aai_contract.connect(indigo).AddFlight("6E2716", "2023-02-14", 1676340000, 1676348100)
        .then(txnResponse =>{
            // Waiting for the receipt
            txnResponse.wait()
                .then((txnReceipt) => {
                    data=txnReceipt.events[0].args;
                    console.log("FlightAdded("+data['flight_id']+",'"+data['number']+"','"+data['airline_code']+"','"+data['date']+"')");
                    //console.log(txnReceipt.events[0].args);
                })
                .catch((err)=>{
                    console.log(err);
                })
        })
        .catch((err)=>{
            console.log(JSON.parse(err.error.body).error.message)
        })
    // Flight seats
    // ECONOMY
    await aai_contract.connect(indigo).AddFlightSeats("6E2716","2023-02-14", "ECONOMY", 150, 2000000000000000000)
    .then(txnResponse =>{
        // Waiting for the receipt
        txnResponse.wait()
            .then((txnReceipt) => {
                data=txnReceipt.events[0].args;
                console.log("FlightSeatsAdded("+data['flight_seat_id']+",'"+data['flight_date']+"','"+data['seat_category']+"','"+data['total_seats']+"','"+data['price']+"')");
                //console.log(txnReceipt.events[0].args);
            })
            .catch((err)=>{
                console.log(err);
            })
    })
    .catch((err)=>{
        console.log(JSON.parse(err.error.body).error.message)
    })
    // BUSINESS
    await aai_contract.connect(indigo).AddFlightSeats("6E2716", "2023-02-14", "BUSINESS", 50, 5000000000000000000)
    .then(txnResponse =>{
        // Waiting for the receipt
        txnResponse.wait()
            .then((txnReceipt) => {
                data=txnReceipt.events[0].args;
                console.log("FlightSeatsAdded("+data['flight_seat_id']+",'"+data['flight_date']+"','"+data['seat_category']+"','"+data['total_seats']+"','"+data['price']+"')");
                //console.log(txnReceipt.events[0].args);
            })
            .catch((err)=>{
                console.log(err);
            })
    })
    .catch((err)=>{
        console.log(JSON.parse(err.error.body).error.message)
    })

}

seeder()