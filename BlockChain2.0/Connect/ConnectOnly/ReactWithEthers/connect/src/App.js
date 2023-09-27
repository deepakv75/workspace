import React, { useEffect, useState } from 'react';
const ethers = require("ethers")

function App() {
    const [connected, setConnected] = useState(false);
    const [chain, setChain] = useState('');
    const [address, setAddress] = useState('');
    const [balance, setBalance] = useState('');

    // Convert Wei to Ether
    function weiToEther(wei) {
        return ethers.formatEther(wei);
    }

    useEffect(() => {
        // Check if MetaMask is installed
        if (typeof window.ethereum !== 'undefined') {
            const provider = new ethers.BrowserProvider(window.ethereum);
            
            (async () => {
                try {
                    // Check if already connected
                    const accounts = await provider.listAccounts();
                    if (accounts.length > 0) {
                        setConnected(true);
                        await updateAccountDetails(provider);

                        // Listen for wallet changes
                        window.ethereum.on('accountsChanged', async (newAccounts) => {
                            if (newAccounts.length === 0) {
                                setConnected(false);
                                resetAccountDetails();
                            } else {
                                setConnected(true);
                                await updateAccountDetails(provider);
                            }
                        });

                        // Listen for chain changes
                        window.ethereum.on('chainChanged', async () => {
                            //const provider = new ethers.BrowserProvider(window.ethereum);
                            await updateAccountDetails(new ethers.BrowserProvider(window.ethereum));
                        });
                    }
                } catch (error) {
                    console.error('Error checking connection:', error);
                }
            })();
        } else {
            console.error('MetaMask is not installed');
        }
    }, []);

    const updateAccountDetails = async (provider) => {
        const signer = await provider.getSigner();
        const accounts = await signer.address;
        const network = await provider.getNetwork();
        console.log(network.chainId)
        const chainName = {
            1: 'Mainnet',
            3: 'Ropsten',
            4: 'Rinkeby',
            5: 'Goerli',
            42: 'Kovan'
            // Add more chains as needed
        }[network.chainId] || 'Unknown Chain';

        setChain(chainName);
        setAddress(accounts);

        // Fetch and display balance
        const balanceWei = await provider.getBalance(accounts);
        setBalance(weiToEther(balanceWei));
    };

    const resetAccountDetails = () => {
        setChain('');
        setAddress('');
        setBalance('');
    };

    const handleConnect = async () => {
        try {
            await window.ethereum.request({ method: 'eth_requestAccounts' });
            await updateAccountDetails(new ethers.providers.Web3Provider(window.ethereum));
        } catch (error) {
            console.error('Error connecting to MetaMask:', error);
        }
    };

    return (
        <div className="App">
            {connected ? (
                <div>
                    <p>Connected Chain: {chain}</p>
                    <p>Connected Address: {address}</p>
                    <p>Balance: {balance} ETH</p>
                </div>
            ) : (
                <button onClick={handleConnect}>Connect to MetaMask</button>
            )}
        </div>
    );
}

export default App;
