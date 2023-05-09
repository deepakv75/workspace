import requests

endpoint = "http://13.127.18.45:5001"

params = {
    'arg': '/KBANFT'
}

### ADD FILE TO IPFS AND SAVE THE HASH ###
response1 = requests.post(endpoint + '/api/v0/files/stat', params=params)
print(response1)
print(response1.text)
hash = response1.text.split(",")[0].split(":")[1].replace('"','')
print(hash)

### CREATE AN ARRAY OF TEST FILES ###
files = {
    'file': open('hanuman.jpeg','rb')
}


params = {
    'arg': '/KBANFT/hanuman.jpeg',
    'create' : True
}


### ADD FILE TO IPFS AND SAVE THE HASH ###
response1 = requests.post(endpoint + '/api/v0/files/write', files=files, params=params)
print(response1)
print(response1.text)
#hash = response1.text.split(",")[1].split(":")[1].replace('"','')
#print(hash)



files = {
    'file': open('hanuman.jpeg','rb')
}

params = {
    'wrap-with-directory': True
}

### ADD FILE TO IPFS AND SAVE THE HASH ###

response1 = requests.post(endpoint + '/api/v0/add', files=files, params=params)
print(response1)
print(response1.text)
hash = response1.text.split(",")[3].split(":")[1].replace('"','')
ipfs_path="https://ipfs.io/ipfs/" + hash + "/hanuman.jpeg"
print(ipfs_path)

params = {
    'arg': '/KBANFT'
}
### ADD FILE TO IPFS AND SAVE THE HASH ###
response1 = requests.post(endpoint + '/api/v0/files/stat', params=params)
print(response1)
print(response1.text)
hash = response1.text.split(",")[0].split(":")[1].replace('"','')
print(hash)
base_URI="https://ipfs.io/ipfs/" + hash +"/"
print(base_URI)