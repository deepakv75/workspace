import os
import binascii
import hashlib
import unicodedata

bits = 128
print("Bytes = " + str(bits//8))
r = os.urandom(bits//8)
# Entropy input from page 137 in Mastering Bitcoin
Entropy_Input = "2041546864449caff939d32d574753fe684d3c947c3346713dd8423e74abcf8c"

#Entropy_Input = r.hex()
print("Entropy : " + Entropy_Input)
random_bin = binascii.unhexlify(Entropy_Input) #random in bin
random_hex = binascii.hexlify(random_bin) #random in hex
bytes = len(random_bin)

hashed_sha256 = hashlib.sha256(random_bin).hexdigest()
print("My sha256: " + str(hashed_sha256))

checksum = bits/32 #8 bits

bin_result = (
    bin(int(random_hex, 16))[2:].zfill(bytes * 8)
    + bin(int(hashed_sha256, 16))[2:].zfill(256)[: bytes * 8 // 32]
)
print("Bin result: " + str(bin_result))

index_list = []
with open("english.txt", "r", encoding="utf-8") as f:
    for w in f.readlines():
        index_list.append(w.strip())

wordlist = []
for i in range(len(bin_result) // 11):
    index = int(bin_result[i*11 : (i+1)*11], 2)
    wordlist.append(index_list[index])

phrase = " ".join(wordlist)
print(phrase)

#TO SEED
normalized_mnemonic = unicodedata.normalize("NFKD", phrase)
password = ""
normalized_passphrase = unicodedata.normalize("NFKD", password)

passphrase = "mnemonic" + normalized_passphrase
mnemonic = normalized_mnemonic.encode("utf-8")
passphrase = passphrase.encode("utf-8")

bin_seed = hashlib.pbkdf2_hmac("sha512", mnemonic, passphrase, 2048)
print(binascii.hexlify(bin_seed[:64]))