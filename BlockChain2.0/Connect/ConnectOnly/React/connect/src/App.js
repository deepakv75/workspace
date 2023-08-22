import React, { useEffect, useState } from 'react';

function App() {
    const [connected, setConnected] = useState(false);
    const [chain, setChain] = useState('');
    const [address, setAddress] = useState('');
    const [balance, setBalance] = useState('');

    // Convert Wei to Ether
    function weiToEther(wei) {
        return (wei / 1e18).toFixed(4);
    }

    useEffect(() => {
        // Check if MetaMask is installed
        if (typeof window.ethereum !== 'undefined') {
            (async () => {
                try {
                    // Check if already connected
                    const accounts = await window.ethereum.request({ method: 'eth_accounts' });
                    if (accounts.length > 0) {
                        setConnected(true);
                        await updateAccountDetails();

                        // Listen for wallet changes
                        window.ethereum.on('accountsChanged', async (newAccounts) => {
                            if (newAccounts.length === 0) {
                                setConnected(false);
                                resetAccountDetails();
                            } else {
                                setConnected(true);
                                await updateAccountDetails();
                            }
                        });

                        // Listen for chain changes
                        window.ethereum.on('chainChanged', async () => {
                            await updateAccountDetails();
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

    const updateAccountDetails = async () => {
        const accounts = await window.ethereum.request({ method: 'eth_accounts' });
        const chainIdHex = await window.ethereum.request({ method: 'eth_chainId' });
        const chainIdDecimal = parseInt(chainIdHex, 16);
        const chainName = {
            1: 'Mainnet',
            3: 'Ropsten',
            4: 'Rinkeby',
            5: 'Goerli',
            42: 'Kovan'
            // Add more chains as needed
        }[chainIdDecimal] || 'Unknown Chain';

        setChain(chainName);
        setAddress(accounts[0]);

        // Fetch and display balance
        const balanceWei = await window.ethereum.request({
            method: 'eth_getBalance',
            params: [accounts[0], 'latest']
        });
        setBalance(weiToEther(Number(balanceWei)));
    };

    const resetAccountDetails = () => {
        setChain('');
        setAddress('');
        setBalance('');
    };

    const handleConnect = async () => {
        try {
            await window.ethereum.request({ method: 'eth_requestAccounts' });
            await updateAccountDetails();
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
