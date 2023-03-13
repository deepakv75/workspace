import './App.css';
import HomePage from "./components/HomePage";
import NewLand from "./components/NewLand";
import Auction from "./components/Auction";
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import Web3 from "web3";

function App() {

  const ethereum = window.ethereum;

  const MyContractJSON = require("./build/LandSale.json");

  const contractAddress = MyContractJSON.networks["5777"].address;
  const contractAbi = MyContractJSON.abi;

  const web3 = new Web3(ethereum);

  const myContract = new web3.eth.Contract(contractAbi, contractAddress);
  
  return (
    <div className="App">
      <Router>
        <Routes>
          <Route path="/" element={ <HomePage myContract={myContract}/>} />  
          <Route path="/register" element={ <NewLand myContract={myContract} web3={web3} />} />
          <Route path="/land/:landId" element={ <Auction myContract={myContract} web3={web3} />} />
        </Routes>
      </Router>
    </div>
  );
}

export default App;
