from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .forms import UserRegistrationForm, NftForm, UserProfileForm, NftMarketPlaceForm
from .models import Category, Nft, Addresses, NftMarketPlace
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.dispatch import receiver
from django.contrib.auth.signals import user_logged_in

from django.contrib.auth.decorators import login_required
from django.conf import settings
import requests
import json, os
from web3 import Web3
from users.crypto import UserCrypto, MarketplaceOwnerCrypto
from web3.exceptions import ContractLogicError

def home(request):
    nft_on_sale = NftMarketPlace.objects.filter(status = 1).select_related("nft").all().order_by('-id')[:10]  
    for i in nft_on_sale:
        i.user_nft = User.objects.filter(addresses__address = i.nft.address).get()
        #user_nft.append(User.objects.filter(addresses__address = request.session['address']))
        #print(i.user_nft)

    return render(request, 'users/home.html', {'nft_on_sale': nft_on_sale})

def register(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            new_user = form.save()
            user_authenticated = authenticate(username=request.POST['username'],password=request.POST['password1'])
                               
            new_user_details = User.objects.get(id=new_user.id)
            #user_crypto = new UserCrypto()

            w3 = Web3(Web3.HTTPProvider(settings.EVM_ENDPOINT))
            #get account and mnemonics
            w3.eth.account.enable_unaudited_hdwallet_features()
            acct, mnemonic = w3.eth.account.create_with_mnemonic()
            #encrypt mnemonics
            #print(mnemonic)
            mnemonic = UserCrypto.encryptstring(mnemonic)
            #encrypt pk_key
            #print(acct.key.hex())
            pk_key = UserCrypto.encryptstring(acct.key.hex())
            address = acct.address
            

            #save data to user_addresses table
            user_address_details = Addresses.objects.create(user_id=new_user_details.id, address = address, pk_key = pk_key, mnemonic = mnemonic)            
            print(pk_key)
            print(mnemonic)
            print(UserCrypto.decryptstring(pk_key))
            print(UserCrypto.decryptstring(mnemonic))
            #user_address_details.save()

            if user_authenticated:
                if user_authenticated.is_active:
                    login(request,user_authenticated)
            # add address to user session
            request.session['address'] = address            

            messages.success(request, f'Your account has been created. You can log in now!')    
            return redirect('user-details')
    else:
        #print(UserCrypto.encryptstring('0x6103e230734d1d4159c44063a5a9a4b1b7b62bc048db4afff6c1f8a252baa095'))
        form = UserRegistrationForm()

    context = {'form': form}
    return render(request, 'users/register.html', context)

def logout_view(request):
  logout(request)
  return redirect('/login/')

@login_required
def mint_now(request):
    endpoint = settings.IPFS_ENDPOINT
    categories = Category.objects.values_list('id', 'name')
    categories = [list(ele) for ele in categories]
    
    if request.method == 'POST':
        form = NftForm(request.POST, request.FILES)        

        if form.is_valid():
            new_mint = form.save(commit=False)
            new_mint.address = request.session['address']
            new_mint.save()
            new_nft = Nft.objects.get(id=new_mint.id)

            print(new_nft.nft_image)
            
            ## CREATE AN ARRAY OF TEST FILES ###
            ## rename uploded image
            img_path_list = str(new_nft.nft_image).split('/')
            print(img_path_list)
            img_name = img_path_list.pop()
            img_extension = img_name[img_name.rfind('.'):]
            new_img_name = str(new_nft.id)+img_extension
            print(new_img_name)
            img_path_list.append(new_img_name)
            new_img_path = '/'.join([str(elem) for elem in img_path_list])
            print(new_img_path)

            os.rename(str(settings.MEDIA_ROOT) + '/' + str(new_nft.nft_image), str(settings.MEDIA_ROOT) + '/' + str(new_img_path))

            files = {
                'file': open(str(settings.MEDIA_ROOT) + '/' + str(new_img_path),'rb')
            }
            
            params = {
                'wrap-with-directory': False
            }

            ### ADD FILE TO IPFS AND SAVE THE HASH ###

            response1 = requests.post(endpoint + '/api/v0/add', files=files, params=params)
            print(response1.text)
            hash = response1.text.split(",")[1].split(":")[1].replace('"','')
            print(hash)

            nft_metadata = {
                'name': new_nft.name,
                "description": new_nft.description,
                "image": "https://ipfs.io/ipfs/"+hash,
            }

            json_metadata = json.dumps(nft_metadata)

            # write in file name <PK>""
            with open(str(settings.MEDIA_ROOT) + '/json/' + str(new_nft.id), 'w') as f:
                f.write(json_metadata)   

            files = {
                'file': open(str(settings.MEDIA_ROOT) + '/json/' + str(new_nft.id), 'rb')             
            }

            params = {
                'arg': '/KBANFT/'+str(new_nft.id),
                'create' : True
            }


            ### ADD FILE TO IPFS AND SAVE THE HASH ###
            response1 = requests.post(endpoint + '/api/v0/files/write', files=files, params=params)
            print(response1)
            
            ### ADD FILE TO IPFS AND SAVE THE HASH ###
            params = {
                'arg': '/KBANFT'
            }
            response1 = requests.post(endpoint + '/api/v0/files/stat', params=params)
            #print(response1)
            #print(response1.text)
            hash = response1.text.split(",")[0].split(":")[1].replace('"','')
            #print(hash)
            base_URI="https://ipfs.io/ipfs/" + hash +"/"
            #print(base_URI)
            #print(response1.text)
            Nft.objects.filter(pk=new_nft.id).update(metadata=json_metadata, nft_image=new_img_path)

            # minting NFT on blockchain            
            try:
                # loading the ABI
                with open(str(settings.CONTRACT_ABI) + '/KBANFT.abi') as keyfile:
                    abi = keyfile.read()
                    
                # Get the aai contract  
                w3 = Web3(Web3.HTTPProvider(settings.EVM_ENDPOINT))
                kbanft_contract=w3.eth.contract(address=settings.CONTRACT_ADDRESS, abi=abi)
                from_address = settings.MARKETPLACE_OWNER_ADDRESS
                from_pk = UserCrypto.decryptstring(settings.MARKETPLACE_OWNER_PK)

                # making transaction
                chain_id = settings.CHAIN_ID
                nonce = w3.eth.get_transaction_count(from_address)
                txn = kbanft_contract.functions.mint(
                    new_nft.address, new_nft.id
                    ).build_transaction({
                        'chainId': chain_id,
                        'nonce': nonce,
                        'gasPrice': w3.eth.gas_price,
                        'from': from_address,
                    })
                
                gas = w3.eth.estimate_gas(txn)
                txn['gas'] = gas

                signed_txn = w3.eth.account.sign_transaction(txn, private_key=from_pk)
                tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
                tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
                #print(tx_receipt)
                rich_logs = kbanft_contract.events.Transfer().process_receipt(tx_receipt)
                #print(rich_logs[0]['args'])

                # setting a base URI for the changed folder cid
                nonce = w3.eth.get_transaction_count(from_address)
                txn = kbanft_contract.functions.setBaseURI(
                    base_URI
                    ).build_transaction({
                        'chainId': chain_id,
                        'nonce': nonce,
                        'gasPrice': w3.eth.gas_price,
                        'from': from_address,
                    })
                
                gas = w3.eth.estimate_gas(txn)
                txn['gas'] = gas

                signed_txn = w3.eth.account.sign_transaction(txn, private_key=from_pk)
                tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
                tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)                
                #print(tx_receipt)
                #rich_logs = kbanft_contract.events.Transfer().process_receipt(tx_receipt)
                #print(rich_logs[0]['args'])

            except Exception as e:
                # set deleted flag in nft table
                Nft.objects.filter(pk=new_nft.id).update(deleted=1)
                print(e)
                        

            return redirect('user-details')

            
    else:
        form = NftForm()

    context = {'form': form, 'categories': categories}
    return render(request, 'users/mint-now.html', context)

@login_required
def user_details(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    my_record = User.objects.get(id=request.user.id)
    form = UserProfileForm(instance = my_record)

    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance = my_record)
        if form.is_valid():
            form.save()

            #messages.success(request, f'Your account has been created. You can log in now!')    
            #return redirect('user-details')       
        
    nft_owened = Nft.objects.filter(owned=1, address=request.session['address'])
    for o in nft_owened:
        o.user_nft = User.objects.filter(addresses__address = o.address).get()

    #nft_owened = [list(ele) for ele in nft_owened]
    #print(nft_owened.count())
    nft_created = Nft.objects.filter(created=1, address=request.session['address'])
    for c in nft_created:
        c.user_nft = User.objects.filter(addresses__address = c.address).get()
    
    nft_on_sale = NftMarketPlace.objects.filter(seller_address=request.session['address'], status = 1).select_related("nft").all()
    for i in nft_on_sale:
        i.user_nft = User.objects.filter(addresses__address = i.nft.address).get()
    #print(nft_on_sale)
    w3 = Web3(Web3.HTTPProvider(settings.EVM_ENDPOINT))    
    
    balance_wei = w3.eth.get_balance(request.session['address'])
    balance = w3.from_wei(balance_wei, 'ether')
    print(balance_wei)

    context = {'form': form, 'owned':nft_owened, 'owned_count':nft_owened.count(), 'nft_created':nft_created, 'created_count':nft_created.count(), 'nft_on_sale' : nft_on_sale, 'nft_on_sale_count' : nft_on_sale.count(), 'balance' : balance}
    return render(request, 'users/user-details.html', context)


def nft_details(request, pk):
    nft_details = Nft.objects.get(id=pk)
    category_details = Category.objects.get(id=nft_details.category_id)
    try:
        # loading the ABI

        with open(str(settings.CONTRACT_ABI) + '/KBANFT.abi') as keyfile:
            abi = keyfile.read()
            
        # Get the aai contract  
        w3 = Web3(Web3.HTTPProvider(settings.EVM_ENDPOINT))
        kbanft_contract=w3.eth.contract(address=settings.CONTRACT_ADDRESS, abi=abi)

        # making transaction
        base_uri = kbanft_contract.functions.tokenURI(nft_details.id).call()
        #print(base_uri)
        
        # get information for marketplace
        #print(request.POST.nft_id)
        nft_mpl_item = NftMarketPlace.objects.filter(nft_id=nft_details.id, status = 1)
        print(nft_mpl_item)
        #exit(0)
    except Exception as e:
        # set deleted flag in nft table          
        print(e)
        
    if request.user.is_authenticated:
        user_address = request.session['address']
    else:
        user_address = None    

    context = { 'nft_details' : nft_details, 'nft_mpl_item' : nft_mpl_item.first(), 'category_details' : category_details, 'contract_address' : settings.CONTRACT_ADDRESS, 'token_uri' : base_uri, 'user_address' : user_address}
    return render(request, 'users/nft-details.html', context)

@login_required
def nft_list(request):
    if request.method == 'POST':
        
        nft_item = NftMarketPlace.objects.filter(nft_id=request.POST['nft_id'], status = 1)
        
        if nft_item.count() < 1:
            #print(request.POST.nft_id)
            form = NftMarketPlaceForm(request.POST)    
            if form.is_valid():
                nft_list = form.save(commit=False)
                nft_list.nft_id = request.POST['nft_id']
                nft_list.price = request.POST['price']
                nft_list.status = 1
                nft_main = Nft.objects.get(id=request.POST['nft_id'])
                nft_list.seller_address = nft_main.address

                try:
                    # loading the ABI
                    with open(str(settings.CONTRACT_ABI) + '/KBANFT.abi') as keyfile:
                        abi_nft = keyfile.read()
                    with open(str(settings.CONTRACT_ABI) + '/KBANFTMarketPlace.abi') as keyfile:
                        abi_market_place = keyfile.read()
                        
                    # Get the aai contract  
                    w3 = Web3(Web3.HTTPProvider(settings.EVM_ENDPOINT))
                    kbanft_contract=w3.eth.contract(address=settings.CONTRACT_ADDRESS, abi=abi_nft)
                    current_user = Addresses.objects.get(address=request.session['address'])
                    from_address = request.session['address']
                    from_pk = UserCrypto.decryptstring(current_user.pk_key)
                    #print(from_pk)
                    
                    # making transaction parameters
                    chain_id = settings.CHAIN_ID
                    nonce = w3.eth.get_transaction_count(from_address)
                    
                    
                    #approve(_approved: address, _tokenId: uint256):
                    txn_approve = kbanft_contract.functions.approve(
                        settings.MARKETPLACE_CONTRACT_ADDRESS, int(nft_list.nft_id)
                        ).build_transaction({
                            'chainId': chain_id,
                            'nonce': nonce,
                            'gasPrice': w3.eth.gas_price,
                            'from': from_address,
                        })
                    
                    gas = w3.eth.estimate_gas(txn_approve)
                    txn_approve['gas'] = gas

                    signed_txn = w3.eth.account.sign_transaction(txn_approve, private_key=from_pk)
                    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
                    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
                    #print(tx_receipt)
                    kbanft_marketplace_contract=w3.eth.contract(address=settings.MARKETPLACE_CONTRACT_ADDRESS, abi=abi_market_place)                    
                    nonce = w3.eth.get_transaction_count(from_address)
                    #from_address = request.session['address']
                    #from_pk = UserCrypto.decryptstring(settings.MARKETPLACE)

                    txn = kbanft_marketplace_contract.functions.listNft(
                        settings.CONTRACT_ADDRESS, int(nft_list.nft_id), w3.to_wei(nft_list.price, 'ether')
                        ).build_transaction({
                            'chainId': chain_id,
                            'nonce': nonce,
                            'gasPrice': w3.eth.gas_price,
                            'from': from_address,
                        })
                    
                    gas = w3.eth.estimate_gas(txn)
                    txn['gas'] = gas

                    signed_txn = w3.eth.account.sign_transaction(txn, private_key=from_pk)
                    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
                    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
                    #print(tx_receipt)
                    rich_logs = kbanft_marketplace_contract.events.NftListed().process_receipt(tx_receipt)
                    #print(rich_logs[0]['args'])
                    nft_list.save()

                
                except Exception as e:
                    # set deleted flag in nft table                    
                    print(e)

                #new_list = NftMarketPlace.objects.get(nft_list.id)
                print(nft_list.id)
                #new_nft = Nft.objects.get(id=nft_list.id)                
        else:
            form = NftMarketPlaceForm(request.POST, nft_item.first())  
              
            if request.POST['list_type'] == 'C':
                #nft_list = form.save(commit=False)
                nft_item = nft_item.first()
                nft_item.status = 3
                try:
                    # loading the ABI                    
                    with open(str(settings.CONTRACT_ABI) + '/KBANFTMarketPlace.abi') as keyfile:
                        abi_market_place = keyfile.read()
                        
                    # Get the aai contract  
                    w3 = Web3(Web3.HTTPProvider(settings.EVM_ENDPOINT))                    
                    current_user = Addresses.objects.get(address=request.session['address'])
                    from_address = request.session['address']
                    from_pk = UserCrypto.decryptstring(current_user.pk_key)
                    #print(from_pk)
                    
                    # making transaction parameters
                    chain_id = settings.CHAIN_ID
                    nonce = w3.eth.get_transaction_count(from_address)

                    kbanft_marketplace_contract=w3.eth.contract(address=settings.MARKETPLACE_CONTRACT_ADDRESS, abi=abi_market_place)                    
                    
                    #from_address = request.session['address']
                    #from_pk = UserCrypto.decryptstring(settings.MARKETPLACE)
                    #cancelNftListing(_nftAddress: address, _tokenId: uint256):
                    txn = kbanft_marketplace_contract.functions.cancelNftListing(
                        settings.CONTRACT_ADDRESS, int(nft_item.nft_id)
                        ).build_transaction({
                            'chainId': chain_id,
                            'nonce': nonce,
                            'gasPrice': w3.eth.gas_price,
                            'from': from_address,
                        })
                    
                    gas = w3.eth.estimate_gas(txn)
                    txn['gas'] = gas

                    signed_txn = w3.eth.account.sign_transaction(txn, private_key=from_pk)
                    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
                    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
                    #print(tx_receipt)
                    rich_logs = kbanft_marketplace_contract.events.NftCanceled().process_receipt(tx_receipt)
                    #print(rich_logs[0]['args'])
                    nft_item.save()

                
                except Exception as e:
                    # set deleted flag in nft table                    
                    print(e)                

            elif request.POST['list_type'] == 'U':
                #nft_list = form.save(commit=False)
                nft_item = nft_item.first()
                nft_item.price = request.POST['price']
                try:
                    # loading the ABI
                    with open(str(settings.CONTRACT_ABI) + '/KBANFTMarketPlace.abi') as keyfile:
                        abi_market_place = keyfile.read()
                        
                    # Get the aai contract  
                    w3 = Web3(Web3.HTTPProvider(settings.EVM_ENDPOINT))                    
                    current_user = Addresses.objects.get(address=request.session['address'])
                    from_address = request.session['address']
                    from_pk = UserCrypto.decryptstring(current_user.pk_key)
                    #print(from_pk)
                    
                    # making transaction parameters
                    chain_id = settings.CHAIN_ID
                    nonce = w3.eth.get_transaction_count(from_address)
                                        
                    kbanft_marketplace_contract=w3.eth.contract(address=settings.MARKETPLACE_CONTRACT_ADDRESS, abi=abi_market_place)                    
                    
                    #from_address = request.session['address']
                    #from_pk = UserCrypto.decryptstring(settings.MARKETPLACE)

                    txn = kbanft_marketplace_contract.functions.updateNftListing(
                        settings.CONTRACT_ADDRESS, int(nft_item.nft_id), w3.to_wei(nft_item.price, 'ether')
                        ).build_transaction({
                            'chainId': chain_id,
                            'nonce': nonce,
                            'gasPrice': w3.eth.gas_price,
                            'from': from_address,
                        })
                    
                    gas = w3.eth.estimate_gas(txn)
                    txn['gas'] = gas

                    signed_txn = w3.eth.account.sign_transaction(txn, private_key=from_pk)
                    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
                    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
                    #print(tx_receipt)
                    #rich_logs = kbanft_marketplace_contract.events.NftListed().process_receipt(tx_receipt)
                    #print(rich_logs[0]['args'])
                    nft_item.save()

                
                except Exception as e:
                    # set deleted flag in nft table                    
                    print(e)

            elif request.POST['list_type'] == 'B':
                nft_item = nft_item.first()                

                try:
                    # loading the ABI
                    with open(str(settings.CONTRACT_ABI) + '/KBANFTMarketPlace.abi') as keyfile:
                        abi_market_place = keyfile.read()
                        
                    # Get the aai contract  
                    w3 = Web3(Web3.HTTPProvider(settings.EVM_ENDPOINT))  
                    #get balance                  
                    balance_wei = w3.eth.get_balance(request.session['address'])
                    balance = w3.from_wei(balance_wei, 'ether')
                    #check balance
                    if balance < nft_item.price:
                        messages.error(request, f'Your balance is not sufficiant. Please add to your balance!')    

                    current_user = Addresses.objects.get(address=request.session['address'])
                    from_address = request.session['address']
                    from_pk = UserCrypto.decryptstring(current_user.pk_key)
                    #print(from_pk)
                    
                    # making transaction parameters
                    chain_id = settings.CHAIN_ID
                    nonce = w3.eth.get_transaction_count(from_address)
                                        
                    kbanft_marketplace_contract=w3.eth.contract(address=settings.MARKETPLACE_CONTRACT_ADDRESS, abi=abi_market_place)                    
                    
                    #from_address = request.session['address']
                    #from_pk = UserCrypto.decryptstring(settings.MARKETPLACE)

                    txn = kbanft_marketplace_contract.functions.buyNft(                        
                        settings.CONTRACT_ADDRESS, int(nft_item.nft_id)
                        ).build_transaction({
                            'chainId': chain_id,
                            'nonce': nonce,
                            'gasPrice': w3.eth.gas_price,
                            'from': from_address,                                    
                            "value" : w3.to_wei(nft_item.price, 'ether'),
                        })
                    
                    gas = w3.eth.estimate_gas(txn)
                    txn['gas'] = gas

                    signed_txn = w3.eth.account.sign_transaction(txn, private_key=from_pk)
                    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
                    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
                    #print(tx_receipt)
                    #rich_logs = kbanft_marketplace_contract.events.NftListed().process_receipt(tx_receipt)
                    #print(rich_logs[0]['args'])

                    #add buyer address in db
                    nft_item.buyer_address = from_address
                    nft_item.status = 3
                    nft_item.save()
                    nft_buy = Nft.objects.get(id=nft_item.nft_id)                    
                    nft_buy.address = from_address
                    nft_buy.save()
                
                except Exception as e:
                    # set deleted flag in nft table                    
                    print(e)                
            

        return redirect('nft-details', pk = request.POST['nft_id'])

@login_required
def nft_transfer(request):
    nft_details = Nft.objects.get(id=request.POST['nft_id'], address=request.session['address'])
    category_details = Category.objects.get(id=nft_details.category_id)

    try:
        # loading the ABI
        with open(str(settings.CONTRACT_ABI) + '/KBANFT.abi') as keyfile:
            abi = keyfile.read()
            
        # Get the aai contract  
        w3 = Web3(Web3.HTTPProvider(settings.EVM_ENDPOINT))
        kbanft_contract=w3.eth.contract(address=settings.CONTRACT_ADDRESS, abi=abi)
        current_user = Addresses.objects.get(address=request.session['address'])
        from_address = request.session['address']
        from_pk = UserCrypto.decryptstring(current_user.pk_key)
        to_address = request.POST['to_address']
        #from_pk = UserCrypto.decryptstring(settings.MARKETPLACE_OWNER_PK)

        # making transaction
        chain_id = settings.CHAIN_ID
        nonce = w3.eth.get_transaction_count(from_address)
        txn = kbanft_contract.functions.transferFrom(
            from_address, to_address, nft_details.id            
            ).build_transaction({
                'chainId': chain_id,
                'nonce': nonce,
                'gasPrice': w3.eth.gas_price,
                'from': from_address,
            })
        
        gas = w3.eth.estimate_gas(txn)
        txn['gas'] = gas

        signed_txn = w3.eth.account.sign_transaction(txn, private_key=from_pk)
        tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
        tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
        print(tx_receipt)
        #rich_logs = kbanft_contract.events.Transfer().process_receipt(tx_receipt)
        #print(rich_logs[0]['args'])
        nft_details.address = to_address
        nft_details.save()
        
    except Exception as e:
        # set deleted flag in nft table        
        print(e)    

    #context = { 'address': request.POST['address'], 'nft_details' : nft_details, 'category_details' : category_details, 'contract_address' : settings.CONTRACT_ADDRESS, 'token_uri' : str(nft_details.id)}
    return redirect('user-details')

@login_required
def nft_confirm(request):


    return redirect('user-details')

@receiver(user_logged_in)
def sig_user_logged_in(sender, user, request, **kwargs):
    # add address to user session
    user_details = User.objects.get(username=user)
    address_details = Addresses.objects.get(user_id=user_details.id)  
    print(user_details.id)  
    request.session['address'] = address_details.address
    print(request.session['address'])

def explore(request):
    categories = Category.objects.values_list('id', 'name')
    #print(categories[0][0])
    #categories = [list(ele) for ele in categories]
    nft_on_sale = NftMarketPlace.objects.filter(status = 1).select_related("nft").all()
    
    for i in nft_on_sale:
        i.user_nft = User.objects.filter(addresses__address = i.nft.address).get()
        #user_nft.append(User.objects.filter(addresses__address = request.session['address']))
        #print(i.user_nft)

    nft_on_sale_art = NftMarketPlace.objects.filter(status = 1).filter(nft__category_id = 1).select_related("nft").all()  

    for i in nft_on_sale_art:
        i.user_nft = User.objects.filter(addresses__address = i.nft.address).get()
      
    nft_on_sale_game = NftMarketPlace.objects.filter(status = 1).filter(nft__category_id = 2).select_related("nft").all()        

    for i in nft_on_sale_game:
        i.user_nft = User.objects.filter(addresses__address = i.nft.address).get()

    nft_on_sale_photo = NftMarketPlace.objects.filter(status = 1).filter(nft__category_id = 3).select_related("nft").all()

    for i in nft_on_sale_photo:
        i.user_nft = User.objects.filter(addresses__address = i.nft.address).get()

    nft_on_sale_music = NftMarketPlace.objects.filter(status = 1).filter(nft__category_id = 4).select_related("nft").all() 

    for i in nft_on_sale_music:
        i.user_nft = User.objects.filter(addresses__address = i.nft.address).get()


    context = {'nft_on_sale' : nft_on_sale,
               'nft_on_sale_art' : nft_on_sale_art,
               'nft_on_sale_game' : nft_on_sale_game,
               'nft_on_sale_music' : nft_on_sale_music,
               'categories' : categories}
    
    return render(request, 'users/explore.html', context)    

def trycode(request):
    #print(UserCrypto.decryptstring('IjB4NDY1NzFlN2ViZDgwODE4MzkzNzg0YjAwNzFjZDUwNGZkZjNjMGRjMTQ1ZWZkMzE0M2UxZmU1ZWNhN2JkYWI2YiI:1q1h2O:aPiqouDC0JYXFHsaI0wTiqMkcWGfkU0Zg4GYlMad_ko'))
    with open(str(settings.CONTRACT_ABI) + '/KBANFT.abi') as keyfile:
            abi = keyfile.read()

    # Get the aai contract  
    w3 = Web3(Web3.HTTPProvider(settings.EVM_ENDPOINT))
    kbanft_contract=w3.eth.contract(address=settings.CONTRACT_ADDRESS, abi=abi)

    # making transaction
    base_uri = kbanft_contract.functions.tokenURI(1).call()
    print("TEST TEST")
    print("TEST TEST" + base_uri)

    return redirect('home')


# def login(request):
#     if request.method == 'POST':
#         form = AuthenticationForm(request.POST)
#         username = request.POST['username']
#         password = request.POST['password']
#         user = authenticate(username=username,password=password)
#         if user:
#             if user.is_active:
#                 login(request,user)
#                 return redirect(reverse('your_success_url'))
#         else:
#             messages.error(request,'username or password not correct')
#             return redirect(reverse('your_login_url'))
        
                
#     else:
#         form = AuthenticationForm()
#     return render(request,'your_template_name.html',{'form':form})

