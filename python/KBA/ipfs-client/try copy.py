import requests

endpoint = "http://13.127.18.45:5001"

#1 Image upload

### CREATE AN ARRAY OF TEST FILES ###
files = {
    'file': open('hanuman.jpeg','rb')
}

params = {
    'wrap-with-directory': False
}

### ADD FILE TO IPFS AND SAVE THE HASH ###

response1 = requests.post(endpoint + '/api/v0/add', files=files, params=params)
print(response1)
hash = response1.text.split(",")[1].split(":")[1].replace('"','')
print(hash)



json = "{
    "name": "ABC",
    "description": "sadf",
    "image": "https://ipfs.io/ipfs/<image-has>",
   }"

# write in file name <PK>""


params = {
    'arg': '/KBANFT/<23>',
    'create' : True
}


### ADD FILE TO IPFS AND SAVE THE HASH ###
response1 = requests.post(endpoint + '/api/v0/files/write', files=files, params=params)
print(response1)
print(response1.text)
#hash = response1.text.split(",")[1].split(":")[1].replace('"','')
#print(hash)



# 1. Upload the image with name and description
# 2. Add a record in NFT table with name and description 
# 3. Get the PK of the record (ex 55 is pk)
# 4. Now rename the asset file of nft as ('55.jpeg') in local asset
# 5. Now upload 55.jpeg to ipfs and get HASH
# 6. Now create a file name "55" and add the json with image has and name and descripiton
# 7. Upload file "55" to ipfs and then NFT contract would be called to create NFT