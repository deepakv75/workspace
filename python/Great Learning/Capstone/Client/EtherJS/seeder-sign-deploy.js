const fs = require('fs');
const solc = require('solc');
const ethers = require("ethers");


const source = fs.readFileSync('AAI-ver2.0.sol', 'utf8');

const input = {
    language: 'Solidity',
    sources: {
       'AAI-ver2.0.sol': {
          content: source,
       },
    },
    settings: {
        "optimizer": {
            "enabled": true,
            "runs" : 200
        },
       outputSelection: {
          '*': {
             '*': [
                "abi",
                "metadata",
                "evm.bytecode",
                "evm.bytecode.sourceMap",
            ],
          },
       },
    },
 };
 const tempFile = JSON.parse(solc.compile(JSON.stringify(input)));
 const contractFile = tempFile.contracts['AAI-ver2.0.sol']['AAI'];

const bytecode = contractFile.evm.bytecode.object;
const abi = contractFile.abi;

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
contract_address = ethers.utils.getAddress('0x0be34a118A532358245D9E276f3D3804f872178b')

var aai_contract;

seeder = async() => {

    // Load the AAI UTC file
    const jsonFile = fs.readFileSync('./keystore/UTC--2023-02-17T02-20-03.725308000Z--6a6610eb4559f72448b1d6def89cedead5b1974a', 'utf8');

    // Load AAI account for send transaction
    var wallet = await new ethers.Wallet.fromEncryptedJson(jsonFile, "123456");
    const aai = await wallet.connect(provider);

    const aai_contract_factory = new ethers.ContractFactory(abi, bytecode, aai);

    aai_contract = await aai_contract_factory.deploy();
    const txReceipt = await aai_contract.deployTransaction.wait();
    console.log(`Contract deployed at address: ${txReceipt.contractAddress}`);
       
        // Register Indigo and add flight data
        await registerAirline("6E", "Indigo", indigo_address, aai)
        .then(async (resolve) =>{
            const indigo = await provider.getSigner(indigo_address);
            await indigo.unlock('123456')//.then(res=>console.log(res))
            .then(async (resolve) =>{
                await addFlightRoute("6E2716", "DEL", "BOM", "02:00:00", "04:15:00",10, 5, indigo)
                .then(async (resolve) =>{
                    await addFlight("6E2716", "2023-02-14", 1676340000, 1676348100,indigo)
                    .then(async (resolve) =>{
                        await addFlightSeats("6E2716","2023-02-14", "ECONOMY", 150, "2000000000000000000", indigo);
                        await addFlightSeats("6E2716", "2023-02-14", "BUSINESS", 50, "5000000000000000000", indigo);
                    })        
                })           
            })
        })
        .catch(err =>{})
      
        // Register Vistara and add flight data
        await registerAirline("UK", "Vistara", vistara_address, aai)
        .then(async (resolve) =>{
            const vistara = await provider.getSigner(vistara_address)
            await vistara.unlock('123456')//.then(res=>console.log(res))
            .then(async (resolve) =>{
                await addFlightRoute("UK995", "DEL", "BOM", "10:20:00", "12:35:00", 4, 2, vistara)
                .then(async (resolve) =>{
                    await addFlight("UK995", "2023-02-14", 1676370000, 1676378100, vistara)
                    .then(async (resolve) =>{
                        await addFlightSeats("UK995", "2023-02-14", "ECONOMY", 150, "2000000000000000000", vistara);
                        await addFlightSeats("UK995", "2023-02-14", "BUSINESS", 50, "5000000000000000000", vistara);
                        await addFlightSeats("UK995", "2023-02-14", "FIRST_CLASS", 10, "8000000000000000000", vistara);
                    })        
                })           
            })
        })
        .catch(err => {})

        // Register Air India and add flight data
        await registerAirline("AI", "Air India", ai_address, aai)
        .then(async (resolve) =>{
            const airindia = await provider.getSigner(ai_address)
            await airindia.unlock('123456')//.then(res=>console.log(res))
            .then(async (resolve) =>{
                await addFlightRoute("AI678", "DEL", "BOM", "09:00:00", "11:20:00", 15, 3, airindia)
                .then(async (resolve) =>{
                    await addFlight("AI678", "2023-02-14", 1676365200, 1676373600, airindia)
                    .then(async (resolve) =>{
                        await addFlightSeats("AI678", "2023-02-14", "ECONOMY", 150, "2000000000000000000", airindia);
                        await addFlightSeats("AI678", "2023-02-14", "BUSINESS", 50, "5000000000000000000", airindia);
                        await addFlightSeats("AI678", "2023-02-14", "FIRST_CLASS", 10, "8000000000000000000", airindia);
                    })        
                })           
            })
        })
        .catch(err => {})

        
        // Unlock Deepak account for send transaction
        const deepak = await provider.getSigner(deepak_address);
        await deepak.unlock('123456')//.then(res=>console.log(res));
        await registerCustomer("Deepak Verma", "deepakv75@gmail.com", deepak)
        .then(async (resolve) =>{})
        .catch(err => {})

        // Unlock Alira account for send transaction
        const alira = await provider.getSigner(alira_address);
        await alira.unlock('123456')//.then(res=>console.log(res));
        await registerCustomer("Huzefa I Rangwala", "huzefa.i.rangwala@gmail.comm", alira)
        .then(async (resolve) =>{
            var override = {value: ethers.utils.parseEther("10.0")}
            await buyTicket("UK995", "2023-02-14", "BUSINESS", 1, override, alira);
            var override = {value: ethers.utils.parseEther("10.0")};
            await buyTicket("AI678","2023-02-14", "FIRST_CLASS", 1, override, alira);
        })
        .catch(err => {})

        // Unlock Srimathi account for send transaction
        const srimathi = await provider.getSigner(srimathi_address);
        await srimathi.unlock('123456')//.then(res=>console.log(res));
        await registerCustomer("Srimathi Chanrasekaran", "shreevnr@gmail.com", srimathi)
        .then(async (resolve) =>{
            var override = {value: ethers.utils.parseEther("40.0")}
            await buyTicket("6E2716","2023-02-14", "ECONOMY", 4, override, srimathi);
            var override = {value: ethers.utils.parseEther("20.0")};
            await buyTicket("AI678","2023-02-14", "FIRST_CLASS", 2, override, srimathi);
        })
        .catch(err => {})

        // Unlock Sudershan account for send transaction
        const sudershan = await provider.getSigner(sudershan_address);
        await sudershan.unlock('123456')//.then(res=>console.log(res));
        await registerCustomer("Sudershan Shastri", "sudershanshastri@gmail.com", sudershan)
        .then(async (resolve) =>{})
        .catch(err => {})

        // Unlock Abhinay account for send transaction
        const abhinay = await provider.getSigner(abhinay_address);
        await abhinay.unlock('123456')//.then(res=>console.log(res));
        await registerCustomer("Abhinay Kumar", "abhinayrevuru@gmail.com", abhinay)
        .then(async (resolve) =>{
            var override = {value: ethers.utils.parseEther("20.0")};
            await buyTicket("UK995", "2023-02-14", "FIRST_CLASS", 1, override, abhinay);
        })
        .catch(err => {})

        // Unlock Jipsy account for send transaction
        const jipsy = await provider.getSigner(jipsy_address);
        await jipsy.unlock('123456')//.then(res=>console.log(res));
        await registerCustomer("Jipsy Sagotra", "jipsy.sagotra@greatlearning.in", jipsy)
        .then(async (resolve) =>{
            var override = {value: ethers.utils.parseEther("20.0")};
            await buyTicket("6E2716","2023-02-14", "ECONOMY", 1, override, jipsy);
            var override = {value: ethers.utils.parseEther("20.0")};
            await buyTicket("UK995", "2023-02-14", "FIRST_CLASS", 1, override, jipsy);
        })
        .catch(err => {})
       
}

registerAirline = async(code, name, address, signer) => {
    return new Promise((resolve, reject) => {
        aai_contract.connect(signer).RegisterAirline(code, name, address)
                .then((txnResponse) =>{
                    txnResponse.wait()
                        .then((txnReceipt) => {
                            resolve(txnReceipt)
                            data=txnReceipt.events[0].args;
                            console.log("AirlineRegistered("+data['airline_id']+",'"+data['code']+"','"+data['name']+"')");
                        })
                })
                .catch((err) => {
                    reject(err)
                    console.log(JSON.parse(err.error.body).error.message);
                });
    });
 }

registerCustomer = async(name, email, signer) => {
    return new Promise((resolve, reject) => {
        aai_contract.connect(signer).RegisterCustomer(name, email)
            .then((txnResponse) =>{
                txnResponse.wait()
                    .then((txnReceipt) => {
                        resolve(txnReceipt)
                        data=txnReceipt.events[0].args;
                        console.log("CustomerRegistered("+data['customer_id']+",'"+data['name']+"','"+data['email']+"')");
                    })
            })
            .catch((err) => {
                reject(err)
                console.log(JSON.parse(err.error.body).error.message)
            });
    });
}

addFlightRoute = async(number, departureCity, arrivalCity, departureTime, arrivalTime, cancelPenalty, delayPenalty, signer) => {
    return new Promise((resolve, reject) => {
        aai_contract.connect(signer).AddFlightRoute(number, departureCity, arrivalCity, departureTime, arrivalTime, cancelPenalty, delayPenalty)
            .then((txnResponse) =>{
                txnResponse.wait()
                    .then((txnReceipt) => {
                        resolve(txnReceipt)
                        data=txnReceipt.events[0].args;
                        console.log("FlightRouteAdded("+data['flight_route_id']+",'"+data['number']+"','"+data['airline_code']+"','"+data['departure_city']+"','"+data['arrival_city']+"')");
                    })
            })
            .catch((err) => {
                console.log(JSON.parse(err.error.body).error.message)
            });
    });
}

addFlight = async(number, date, departureTimestamp, arrivalTimestamp, signer) => {
    return new Promise((resolve, reject) => {
        aai_contract.connect(signer).AddFlight(number, date, departureTimestamp, arrivalTimestamp)
            .then((txnResponse) =>{
                txnResponse.wait()
                    .then((txnReceipt) => {
                        resolve(txnReceipt)
                        data=txnReceipt.events[0].args;
                        console.log("FlightAdded("+data['flight_id']+",'"+data['number']+"','"+data['airline_code']+"','"+data['date']+"')");
                    })
            })
            .catch((err) => {
                console.log(JSON.parse(err.error.body).error.message)
            });
    });
}

addFlightSeats = async(number, date, seat_category, total_seats, seat_price, signer) => {
    return new Promise((resolve, reject) => {
        aai_contract.connect(signer).AddFlightSeats(number, date, seat_category, total_seats, seat_price)
            .then((txnResponse) =>{
                txnResponse.wait()
                    .then((txnReceipt) => {
                        resolve(txnReceipt)
                        data=txnReceipt.events[0].args;
                        console.log("FlightSeatsAdded("+data['flight_seat_id']+",'"+data['flight_number']+"','"+data['flight_date']+"','"+data['seat_category']+"','"+data['total_seats']+"','"+data['price']+"')");
                    })
            })
            .catch((err) => {
                console.log(JSON.parse(err.error.body).error.message)
            });
    });
 
}

buyTicket = async(number, date, seat_category, total_seats, override, signer) => {
    return new Promise((resolve, reject) => {
    aai_contract.connect(signer).BuyTicket(number, date, seat_category, total_seats, override)
         .then((txnResponse) =>{
             txnResponse.wait()
                 .then((txnReceipt) => {
                    resolve(txnReceipt)
                     data=txnReceipt.events[0].args;
                     console.log("TicketIssued("+data['confirmation_id']+",'"+data['flight_number']+"','"+data['flight_date']+"','"+data['seat_category']+"','"+data['departure_time']+"','"+data['arrival_time']+"','"+data['price']+"')");
                 })
         })
         .catch((err) => {
            console.log(JSON.parse(err.error.body).error.message)
         });
    });
}

seeder()