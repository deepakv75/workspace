## we will import libraries
import json as _json
import datetime as _dtime
import hashlib as _hashlib

## now we create a block chain class
class BlockChain:
    def __init__(self):
        ## define a list
        self.chain = list()
        ## create a dict for genesis block
        genesis_block = self._create_block_payment(data="Genesis Block", proof=1, previous_hash="0", index=1)

    ## now create a function to add this to our chain, this will add our genesis block to this chain
        self.chain.append(genesis_block)

    ## now lets create a miner block for doing mining and validation and send it to other nodes
    def miner_block(self, data: str) -> dict:
        ## we will need a previous block hash to mine
        previous_block = self.get_previous_block()
        previous_proof = previous_block["proof"]
        index = len(self.chain)+1
        ##current_block = self.chain[index[-1]]
        proof = self._proof_of_work(previous_proof=previous_proof, index=index, data=data) ## we will create a function for this
        ## we need to get previous hash
        ## we need a function that will first has h a block
        previous_hash = self._hash_the_block(block=previous_block)
        ###my_hash = self._hash_the_block(block=current_block)
        block = self._create_block_payment(data=data,proof=proof, previous_hash=previous_hash, index=index)
        ## we will append our new block
        self.chain.append(block)
        return block

    def _hash_the_block(self, block: dict) -> str:
        ## we wil hash a block and return a cryptographic hash value of that block dict
        encrypted_block = _json.dumps(block, sort_keys=True).encode()
        return _hashlib.sha256(encrypted_block).hexdigest()


    def _math_digest(self, new_proof:int, previous_proof: int, index: str, data: str) -> bytes:
        ## we can do something complex here, i am keeping it simple logic
        math_digest = str(new_proof +1 - previous_proof +1 + index) + data
        return math_digest.encode()

    ## proof of work function which will take previous proof and index with data
    def _proof_of_work(self, previous_proof: str, index: int, data: str) -> int:
        ## proof of work we wil start with 1 and it should go through from 1 to a certain number 
        ## and should stop at point it meets the requirement
        ## we will define that requirement
        new_proof = 1
        check_proof = False ## set to false
        ## here we check the flag of proof
        while not check_proof:
           ## print(new_proof)
            math_digest = self._math_digest(new_proof=new_proof, previous_proof=previous_proof, index=index, data=data)
            hash_code = _hashlib.sha256(math_digest).hexdigest()
            ## now we set some requirement for miner to do check proof
            if hash_code[:3]== "000": ## we can increase this value tomore and that will make it more complicated
                check_proof = True ## if the requirement ismet the check proof will be true
            else:
                new_proof += 1
        return new_proof


    ## lets create the previous block function
    def get_previous_block(self) -> dict:
        return self.chain[-1] ## this is for last element

    ## we willfirst define a block 
    def _create_block_payment(self, data: str, proof: int, previous_hash: str, index: int) -> dict:
        block = {
            "index": index,
            "timestamp": str(_dtime.datetime.now()), ## we have to convert this to str
            "data": data,
            "proof": proof,
            "previous_hash": previous_hash,
        }
        return block

    ## function to validate the block
    def validate_the_chain(self) -> bool:
        ## this will just return block is valid true/false
        current_block = self.chain[0] ## will start with genesis block
        block_index = 1 ## index of genesis block
## we loop through actual lists here
        while block_index < len(self.chain):
            next_block = self.chain[block_index]
            # if the previous hash of the next block is not the same as the hash of the current block it is referring to then it will return false
            if next_block["previous_hash"] != self._hash_the_block(current_block):
                return False
            current_proof = current_block["proof"]
            next_index, next_data, new_proof = (
                next_block["index"], 
                next_block["data"], 
                next_block["proof"],
            )
            hash_code = _hashlib.sha256(self._math_digest(new_proof=new_proof,previous_proof=current_proof, index=next_index, data=next_data,)).hexdigest()

            if hash_code[:3] != "000":
                return False
            ## keep checking until one of the conditions is not matching the above criteria otherwise if it donest then return true at end
            current_block = next_block
            block_index += 1
        return True

