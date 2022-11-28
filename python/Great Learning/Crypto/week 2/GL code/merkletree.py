import hashlib

def create_hash_list(transactions):
    new_hash_list = []
    for index in range(len(transactions)):
        
        # Following statement computes single hash
        x = hashlib.sha256(transactions[index].encode()).hexdigest() 
        
        # Use the following statement to calculate the double hash
        # x = hashlib.sha256(x.encode()).hexdigest()
        
        new_hash_list.append(x)
        print(f"{transactions[index]} - {new_hash_list[index]}")
        
    return new_hash_list

def create_merkle(hash_list, transactions):
    if not hash_list:
        print("Empty list")
        return None
    
    if len(hash_list) == 1:
        return hash_list[0]
    
    while len(hash_list) > 1:
        new_hash_list = []
        new_transactions_list = []
        # Make number of entries even in the list
        if len(hash_list) %2 != 0:
            hash_list.append(hash_list[-1])
            transactions.append(transactions[-1])

        counter = 0
        for index in range(0, len(hash_list), 2):
            concatenated_transactions = transactions[index] + "+" + transactions[index+1]
            new_transactions_list.append(concatenated_transactions)
            concatenated_hash = hash_list[index] + hash_list[index+1]
            new_hash_list.append(hashlib.sha256(concatenated_hash.encode()).hexdigest())
            print(f"{new_transactions_list[counter]} - {new_hash_list[counter]}")
            counter += 1


        hash_list = new_hash_list
        transactions = new_transactions_list
        print()
    
    return hash_list[0]
    
transactions = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]
hash_list = create_hash_list(transactions)
print()
merkle_root = create_merkle(hash_list, transactions)    
print(merkle_root)