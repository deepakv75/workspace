const Web3 = require('web3');
const fs = require('fs');

// Connecting the RPC-Provider
const web3 = new Web3("http://localhost:8545"); 

// AAI Addresss
aai_address = web3.utils.toChecksumAddress('0x6a6610EB4559f72448B1d6def89ceDead5b1974a')
// Airline Address
indigo_address = web3.utils.toChecksumAddress('0x8012EBdff2C54324c608D73a8E8bB16d9c263b4C')
vistara_address = web3.utils.toChecksumAddress('0xc23C267E6AfA4ceBfd703AE87d2Ee0fB128c0EEf')
ai_address = web3.utils.toChecksumAddress('0x15BCC9cEeeF977aa31ebd9d6b5eB7Eef995FdD71')
// Customer Address
deepak_address = web3.utils.toChecksumAddress('0x10297c8905B4c3762385dD2CBa6810856521235a')
alira_address = web3.utils.toChecksumAddress('0x471042971FD441D75CAfA3Dd30a94d864df08229')
sudershan_address = web3.utils.toChecksumAddress('0x2e557763A6Ca560307De1820c1bCCE6d9E5abA72')
srimathi_address = web3.utils.toChecksumAddress('0x8404F1A6654fa8C567a2138d2Ce0234f90277683')
abhinay_address = web3.utils.toChecksumAddress('0x7706b51CF2f7d2Cf43b3844838d26473a9Bc785A')
jipsy_address = web3.utils.toChecksumAddress('0xD4D165dEC45406FC15e1E5692545F2aF9760eb45')
// AAI Contract Addres
contract_address = web3.utils.toChecksumAddress('0x388b86F868b67CDaE4B9D75542d8d57E26536c40')

seeder = async() => {
    
    var abi = JSON.parse(fs.readFileSync("AAI.abi"));   
    const aai_contract = await new web3.eth.Contract(abi, contract_address);
    //console.log(await web3.eth.getBalance(aai_contract._address))
    // Unlock AAI account for send transaction
    await web3.eth.personal.unlockAccount(aai_address, "123456")
        .then(console.log('AAI Account unlocked!'));
    // Register Indigo and add flight data
    await aai_contract.methods.RegisterAirline("6E", "Indigo", indigo_address).send({from:aai_address})
        .then(async (receipt) => {
            var eventName=Object.keys(receipt.events)
            var data=receipt.events[eventName].returnValues;
            console.log("AirlineRegistered("+data['airline_id']+",'"+data['code']+"','"+data['name']+"')");
            await web3.eth.personal.unlockAccount(indigo_address, "123456")
            .then(console.log('Indigo Account unlocked!'));
            await aai_contract.methods.AddFlightRoute("6E2716", "DEL", "BOM", "02:00:00", "04:15:00",10, 5).send({from:indigo_address})
                .then(async (receipt) =>{
                    var eventName=Object.keys(receipt.events)
                    var data=receipt.events[eventName].returnValues;
                    console.log("FlightRouteAdded("+data['flight_route_id']+",'"+data['number']+"','"+data['airline_code']+"','"+data['departure_city']+"','"+data['arrival_city']+"')");
                    await aai_contract.methods.AddFlight("6E2716", "2023-02-14", 1676340000, 1676348100).send({from:indigo_address})
                        .then(async (receipt) =>{
                            var eventName=Object.keys(receipt.events)
                            var data=receipt.events[eventName].returnValues;
                            console.log("FlightAdded("+data['flight_id']+",'"+data['number']+"','"+data['airline_code']+"','"+data['date']+"')");
                            await aai_contract.methods.AddFlightSeats("6E2716","2023-02-14", "ECONOMY", 150, "2000000000000000000").send({from:indigo_address})
                            .then(async (receipt) =>{
                                var eventName=Object.keys(receipt.events)
                                var data=receipt.events[eventName].returnValues;
                                console.log("FlightSeatsAdded("+data['flight_seat_id']+",'"+data['flight_number']+"','"+data['flight_date']+"','"+data['seat_category']+"','"+data['total_seats']+"','"+data['price']+"')");
                            })
                            await aai_contract.methods.AddFlightSeats("6E2716", "2023-02-14", "BUSINESS", 50, "5000000000000000000").send({from:indigo_address})
                            .then(async (receipt) =>{
                                var eventName=Object.keys(receipt.events)
                                var data=receipt.events[eventName].returnValues;
                                console.log("FlightSeatsAdded("+data['flight_seat_id']+",'"+data['flight_number']+"','"+data['flight_date']+"','"+data['seat_category']+"','"+data['total_seats']+"','"+data['price']+"')");
                            })
                        })
                })
        })
        .catch((error) => {
            console.error(error.message)
        })

        await aai_contract.methods.RegisterAirline("UK", "Vistara", vistara_address).send({from:aai_address})
        .then(async (receipt) => {
            var eventName=Object.keys(receipt.events)
            var data=receipt.events[eventName].returnValues;
            console.log("AirlineRegistered("+data['airline_id']+",'"+data['code']+"','"+data['name']+"')");
            await web3.eth.personal.unlockAccount(vistara_address, "123456")
            .then(console.log('Vistara Account unlocked!'));
            await aai_contract.methods.AddFlightRoute("UK995", "DEL", "BOM", "10:20:00", "12:35:00", 4, 2).send({from:vistara_address})
                .then(async (receipt) =>{
                    var eventName=Object.keys(receipt.events)
                    var data=receipt.events[eventName].returnValues;
                    console.log("FlightRouteAdded("+data['flight_route_id']+",'"+data['number']+"','"+data['airline_code']+"','"+data['departure_city']+"','"+data['arrival_city']+"')");
                    await aai_contract.methods.AddFlight("UK995", "2023-02-14", 1676370000, 1676378100).send({from:vistara_address})
                        .then(async (receipt) =>{
                            var eventName=Object.keys(receipt.events)
                            var data=receipt.events[eventName].returnValues;
                            console.log("FlightAdded("+data['flight_id']+",'"+data['number']+"','"+data['airline_code']+"','"+data['date']+"')");
                            await aai_contract.methods.AddFlightSeats("UK995", "2023-02-14", "ECONOMY", 150, "2000000000000000000").send({from:vistara_address})
                            .then(async (receipt) =>{
                                var eventName=Object.keys(receipt.events)
                                var data=receipt.events[eventName].returnValues;
                                console.log("FlightSeatsAdded("+data['flight_seat_id']+",'"+data['flight_number']+"','"+data['flight_date']+"','"+data['seat_category']+"','"+data['total_seats']+"','"+data['price']+"')");
                            })
                            await aai_contract.methods.AddFlightSeats("UK995", "2023-02-14", "BUSINESS", 50, "5000000000000000000").send({from:vistara_address})
                            .then(async (receipt) =>{
                                var eventName=Object.keys(receipt.events)
                                var data=receipt.events[eventName].returnValues;
                                console.log("FlightSeatsAdded("+data['flight_seat_id']+",'"+data['flight_number']+"','"+data['flight_date']+"','"+data['seat_category']+"','"+data['total_seats']+"','"+data['price']+"')");
                            })
                            await aai_contract.methods.AddFlightSeats("UK995", "2023-02-14", "FIRST_CLASS", 10, "8000000000000000000").send({from:vistara_address})
                            .then(async (receipt) =>{
                                var eventName=Object.keys(receipt.events)
                                var data=receipt.events[eventName].returnValues;
                                console.log("FlightSeatsAdded("+data['flight_seat_id']+",'"+data['flight_number']+"','"+data['flight_date']+"','"+data['seat_category']+"','"+data['total_seats']+"','"+data['price']+"')");
                            })
                        })
                })
        })
        .catch((error) => {
            console.error(error.message)
        })

        await aai_contract.methods.RegisterAirline("AI", "Air India", ai_address).send({from:aai_address})
        .then(async (receipt) => {
            var eventName=Object.keys(receipt.events)
            var data=receipt.events[eventName].returnValues;
            console.log("AirlineRegistered("+data['airline_id']+",'"+data['code']+"','"+data['name']+"')");
            await web3.eth.personal.unlockAccount(ai_address, "123456")
            .then(console.log('AirIndia Account unlocked!'));
            await aai_contract.methods.AddFlightRoute("AI678", "DEL", "BOM", "09:00:00", "11:20:00", 15, 3).send({from:ai_address})
                .then(async (receipt) =>{
                    var eventName=Object.keys(receipt.events)
                    var data=receipt.events[eventName].returnValues;
                    console.log("FlightRouteAdded("+data['flight_route_id']+",'"+data['number']+"','"+data['airline_code']+"','"+data['departure_city']+"','"+data['arrival_city']+"')");
                    await aai_contract.methods.AddFlight("AI678", "2023-02-14", 1676365200, 1676373600).send({from:ai_address})
                        .then(async (receipt) =>{
                            var eventName=Object.keys(receipt.events)
                            var data=receipt.events[eventName].returnValues;
                            console.log("FlightAdded("+data['flight_id']+",'"+data['number']+"','"+data['airline_code']+"','"+data['date']+"')");
                            await aai_contract.methods.AddFlightSeats("AI678", "2023-02-14", "ECONOMY", 150, "2000000000000000000").send({from:ai_address})
                            .then(async (receipt) =>{
                                var eventName=Object.keys(receipt.events)
                                var data=receipt.events[eventName].returnValues;
                                console.log("FlightSeatsAdded("+data['flight_seat_id']+",'"+data['flight_number']+"','"+data['flight_date']+"','"+data['seat_category']+"','"+data['total_seats']+"','"+data['price']+"')");
                            })
                            await aai_contract.methods.AddFlightSeats("AI678", "2023-02-14", "BUSINESS", 50, "5000000000000000000").send({from:ai_address})
                            .then(async (receipt) =>{
                                var eventName=Object.keys(receipt.events)
                                var data=receipt.events[eventName].returnValues;
                                console.log("FlightSeatsAdded("+data['flight_seat_id']+",'"+data['flight_number']+"','"+data['flight_date']+"','"+data['seat_category']+"','"+data['total_seats']+"','"+data['price']+"')");
                            })
                            await aai_contract.methods.AddFlightSeats("AI678", "2023-02-14", "FIRST_CLASS", 10, "8000000000000000000").send({from:ai_address})
                            .then(async (receipt) =>{
                                var eventName=Object.keys(receipt.events)
                                var data=receipt.events[eventName].returnValues;
                                console.log("FlightSeatsAdded("+data['flight_seat_id']+",'"+data['flight_number']+"','"+data['flight_date']+"','"+data['seat_category']+"','"+data['total_seats']+"','"+data['price']+"')");
                            })
                        })
                })
        })
        .catch((error) => {
            console.error(error.message)
        })
        
        // Unlock Deepak account for send transaction
        await web3.eth.personal.unlockAccount(deepak_address, "123456")
        .then(async () => {
            console.log('Deepak Account unlocked!')
            await aai_contract.methods.RegisterCustomer("Deepak Verma", "deepakv75@gmail.com").send({from:deepak_address})
            .then(async (receipt) => {
                var eventName=Object.keys(receipt.events)
                var data=receipt.events[eventName].returnValues;
                console.log("CustomerRegistered("+data['customer_id']+",'"+data['name']+"','"+data['email']+"')");
            })
            .catch((error) => {
                console.error(error.message)
            })
        });

        // Unlock Alira account for send transaction
        await web3.eth.personal.unlockAccount(alira_address, "123456")
        .then(async () => {
            console.log('Ali Account unlocked!')
            await aai_contract.methods.RegisterCustomer("Huzefa I Rangwala", "huzefa.i.rangwala@gmail.comm").send({from:alira_address})
            .then(async (receipt) => {
                var eventName=Object.keys(receipt.events)
                var data=receipt.events[eventName].returnValues;
                console.log("CustomerRegistered("+data['customer_id']+",'"+data['name']+"','"+data['email']+"')");
                await aai_contract.methods.BuyTicket("UK995", "2023-02-14", "BUSINESS", 1).send({from:alira_address, value: web3.utils.toWei('10', 'ether')})
                .then(async (receipt) => {
                    var eventName=Object.keys(receipt.events)
                    var data=receipt.events[eventName].returnValues;
                    console.log("TicketIssued("+data['confirmation_id']+",'"+data['flight_number']+"','"+data['flight_date']+"','"+data['seat_category']+"','"+data['departure_time']+"','"+data['arrival_time']+"','"+data['price']+"')");
                })
                await aai_contract.methods.BuyTicket("AI678","2023-02-14", "FIRST_CLASS", 1).send({from:alira_address, value: web3.utils.toWei('10', 'ether')})
                .then(async (receipt) => {
                    var eventName=Object.keys(receipt.events)
                    var data=receipt.events[eventName].returnValues;
                    console.log("TicketIssued("+data['confirmation_id']+",'"+data['flight_number']+"','"+data['flight_date']+"','"+data['seat_category']+"','"+data['departure_time']+"','"+data['arrival_time']+"','"+data['price']+"')");
                })
            })
            .catch((error) => {
                console.error(error.message)
            })
        });

        // Unlock SUDERSHAN account for send transaction
        await web3.eth.personal.unlockAccount(sudershan_address, "123456")
        .then(async () => {
            console.log('Sudershan Account unlocked!')
            await aai_contract.methods.RegisterCustomer("Sudershan Shastri", "sudershanshastri@gmail.com").send({from:sudershan_address})
            .then(async (receipt) => {
                var eventName=Object.keys(receipt.events)
                var data=receipt.events[eventName].returnValues;
                console.log("CustomerRegistered("+data['customer_id']+",'"+data['name']+"','"+data['email']+"')");
            })
            .catch((error) => {
                console.error(error.message)
            })
        });
        
        // Unlock Srimathi account for send transaction
        await web3.eth.personal.unlockAccount(srimathi_address, "123456")
        .then(async () => {
            console.log('Srimathi Account unlocked!')
            await aai_contract.methods.RegisterCustomer("Srimathi Chanrasekaran", "shreevnr@gmail.com").send({from:srimathi_address})
            .then(async (receipt) => {
                var eventName=Object.keys(receipt.events)
                var data=receipt.events[eventName].returnValues;
                console.log("CustomerRegistered("+data['customer_id']+",'"+data['name']+"','"+data['email']+"')");
                await aai_contract.methods.BuyTicket("6E2716","2023-02-14", "ECONOMY", 4).send({from:srimathi_address, value: web3.utils.toWei('50', 'ether')})
                .then(async (receipt) => {
                    //console.log(receipt.events)
                    var eventName=Object.keys(receipt.events)
                    var data=receipt.events[eventName][0].returnValues;
                    console.log("TicketIssued("+data['confirmation_id']+",'"+data['flight_number']+"','"+data['flight_date']+"','"+data['seat_category']+"','"+data['departure_time']+"','"+data['arrival_time']+"','"+data['price']+"')");
                })
                await aai_contract.methods.BuyTicket("AI678","2023-02-14", "FIRST_CLASS", 2).send({from:srimathi_address, value: web3.utils.toWei('30', 'ether')})
                .then(async (receipt) => {
                    var eventName=Object.keys(receipt.events)
                    var data=receipt.events[eventName][0].returnValues;
                    console.log("TicketIssued("+data['confirmation_id']+",'"+data['flight_number']+"','"+data['flight_date']+"','"+data['seat_category']+"','"+data['departure_time']+"','"+data['arrival_time']+"','"+data['price']+"')");
                })
            })
            .catch((error) => {
                console.error(error.message)
            })
        });

        // Unlock Abhinay account for send transaction
        await web3.eth.personal.unlockAccount(abhinay_address, "123456")
        .then(async () => {
            console.log('Abhinay Account unlocked!')
            await aai_contract.methods.RegisterCustomer("Abhinay Kumar", "abhinayrevuru@gmail.com").send({from:abhinay_address})
            .then(async (receipt) => {
                var eventName=Object.keys(receipt.events)
                var data=receipt.events[eventName].returnValues;
                console.log("CustomerRegistered("+data['customer_id']+",'"+data['name']+"','"+data['email']+"')");
                await aai_contract.methods.BuyTicket("UK995", "2023-02-14", "FIRST_CLASS", 1).send({from:abhinay_address, value: web3.utils.toWei('40', 'ether')})
                .then(async (receipt) => {
                    var eventName=Object.keys(receipt.events)
                    var data=receipt.events[eventName].returnValues;
                    console.log("TicketIssued("+data['confirmation_id']+",'"+data['flight_number']+"','"+data['flight_date']+"','"+data['seat_category']+"','"+data['departure_time']+"','"+data['arrival_time']+"','"+data['price']+"')");
                })
            })
            .catch((error) => {
                console.error(error.message)
            })
        });

        // Unlock Jipsy account for send transaction
        await web3.eth.personal.unlockAccount(jipsy_address, "123456")
        .then(async () => {
            console.log('Jipsy Account unlocked!')
            await aai_contract.methods.RegisterCustomer("Jipsy Sagotra", "jipsy.sagotra@greatlearning.in").send({from:jipsy_address})
            .then(async (receipt) => {
                var eventName=Object.keys(receipt.events)
                var data=receipt.events[eventName].returnValues;
                console.log("CustomerRegistered("+data['customer_id']+",'"+data['name']+"','"+data['email']+"')");
                await aai_contract.methods.BuyTicket("6E2716","2023-02-14", "ECONOMY", 1).send({from:jipsy_address, value: web3.utils.toWei('40', 'ether')})
                .then(async (receipt) => {
                    var eventName=Object.keys(receipt.events)
                    var data=receipt.events[eventName].returnValues;
                    console.log("TicketIssued("+data['confirmation_id']+",'"+data['flight_number']+"','"+data['flight_date']+"','"+data['seat_category']+"','"+data['departure_time']+"','"+data['arrival_time']+"','"+data['price']+"')");
                })
                await aai_contract.methods.BuyTicket("UK995", "2023-02-14", "FIRST_CLASS", 1).send({from:jipsy_address, value: web3.utils.toWei('20', 'ether')})
                .then(async (receipt) => {
                    var eventName=Object.keys(receipt.events)
                    var data=receipt.events[eventName].returnValues;
                    console.log("TicketIssued("+data['confirmation_id']+",'"+data['flight_number']+"','"+data['flight_date']+"','"+data['seat_category']+"','"+data['departure_time']+"','"+data['arrival_time']+"','"+data['price']+"')");
                })
            })
            .catch((error) => {
                console.error(error.message)
            })
        });
}

seeder();