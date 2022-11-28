
from pymerkle import MerkleTree

def create_merkle(transactions):
    tree = MerkleTree(security=False)
    # Populate tree with some records
    for data in transactions:
       tree.encrypt(data)
    print(tree)
    return tree.get_root_hash()
    

if __name__ == "__main__":
    transactions = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]
    merkle_root = create_merkle(transactions)
    print(merkle_root)
    
