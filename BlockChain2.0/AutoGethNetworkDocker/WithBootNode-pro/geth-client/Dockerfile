FROM ethereum/client-go:v1.10.26

COPY genesis.json /tmp

RUN geth init /tmp/genesis.json \
    && rm -f ~/.ethereum/geth/nodekey 
    
ENTRYPOINT ["geth"]