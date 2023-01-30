#!/bin/bash
geth attach myeth.net/member-node/data/geth.ipc <<EOF
    for (var i=0; i<4; i++){
        personal.unlockAccount(eth.accounts[i],"123456",0);
    }
exit
EOF