## we create a wrapper to wrap the block cahi in to fastapi

import fastapi as _fastapi
import blockchain as _blockchain

blockchain = _blockchain.BlockChain()
app = _fastapi.FastAPI()

## now we create the end point to mine the block
@app.post("/miner_block")
def miner_block(data: str):
    if not blockchain.validate_the_chain():
        return _fastapi.HTTPException(status_code=400, detail="The chain is invalid")
    block = blockchain.miner_block(data=data)
    return block

## create another end point to return entire block chain data
@app.get("/blockchain/")
def get_blockchain():
    if not blockchain.validate_the_chain():
        return _fastapi.HTTPException(status_code=400, detail="The chain is invalid")
    chain = blockchain.chain
    return chain

### end point to validate
@app.get("/validate/")
def validate_the_chain():
    if not blockchain.validate_the_chain():
        return _fastapi.HTTPException(status_code=400, detail="The chain is invalid")
    return blockchain.validate_the_chain()


## end point that returns the previous block
@app.get("/previous_block/")
def previous_block():
    if not blockchain.validate_the_chain():
        return _fastapi.HTTPException(status_code=400, detail="The chain is invalid")
    return blockchain.get_previous_block()