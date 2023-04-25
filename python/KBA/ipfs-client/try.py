import requests

endpoint = "http://13.127.18.45:5001"

### CREATE AN ARRAY OF TEST FILES ###
files = {
    'file': open('hanuman.jpeg','rb')
}
params = {
    'wrap-with-directory': True
}

### ADD FILE TO IPFS AND SAVE THE HASH ###
'''
response1 = requests.post(endpoint + '/api/v0/add', files=files, params=params)
print(response1)
print(response1.text)
hash = response1.text.split(",")[1].split(":")[1].replace('"','')
print(hash)
'''

params = {
    'arg': '/nft2/hanuman.jpeg',
    'create' : True
}


### ADD FILE TO IPFS AND SAVE THE HASH ###
response1 = requests.post(endpoint + '/api/v0/files/write', files=files, params=params)
print(response1)
print(response1.text)
#hash = response1.text.split(",")[1].split(":")[1].replace('"','')
#print(hash)

