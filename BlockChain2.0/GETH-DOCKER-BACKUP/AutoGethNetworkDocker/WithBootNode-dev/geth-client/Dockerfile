FROM ethereum/client-go:alltools-latest

COPY genesis.json /tmp

RUN geth init /tmp/genesis.json \
    && rm -f ~/.ethereum/geth/nodekey 
    
ENTRYPOINT ["geth"]