# SPDX-License-Identifier: MIT
# @version 0.3.7
# @dev Implementation of ERC-721 non-fungible token Market Place.
# @author Deepak Verma and PrithwiRaj Basu
# Modified from: https://github.com/jrmunchkin/nft-marketplace-vyper/blob/main/contracts/NftMarketplace.vy
# Modified from: https://github.com/MikeSpa/nft-marketplace-vyper/blob/main/contracts/NFTMarketPlace.vy

from vyper.interfaces import ERC721

struct Listing:
    price: uint256
    seller: address
    status: uint8 # 0-DOESNT EXIST, 1-OPEN, 2-SOLD, 3-CANCELED

s_listings: HashMap[address, HashMap[uint256, Listing]]

# @dev Address of owner of the market place
owner: address

listingFee: uint256 # in wei
sellingFee: uint256 # in %

event NftListed:
    seller: indexed(address)
    nftAddress: indexed(address)
    tokenId: indexed(uint256)
    price: uint256

event NftBought:
    buyer: indexed(address)
    nftAddress: indexed(address)
    tokenId: indexed(uint256)
    price: uint256

event NftCanceled:
    seller: indexed(address)
    nftAddress: indexed(address)
    tokenId: indexed(uint256)

event ProceedsWithdraw:
    seller: indexed(address)
    amount: uint256


@external
def __init__():
    self.owner = msg.sender
    self.listingFee = 0
    self.sellingFee = 0

@external
def setListingFee(_newFee: uint256):
    assert msg.sender == self.owner, "MarketPlace: Only the owner can do that"
    self.listingFee = _newFee

@external
def setSellingFee(_newFee: uint256):
    assert msg.sender == self.owner, "MarketPlace: Only the owner can do that"
    self.sellingFee = _newFee

@payable
@external
def listNft(_nftAddress: address, _tokenId: uint256, _price: uint256):
    """
    @notice Allow user to list any NFT thanks to the NFT contract address and the token id
    @param _nftAddress Address of the NFT collection
    @param _tokenId Token id of the NFT item
    @param _price Price the user wish to sell his NFT
    @dev emit an event NftListed when the NFT has been listed
    Check that the NFT has not been already listed
    Check that the NFT belongs to the user
    """
    assert msg.value >= self.listingFee, "MarketPlace: Amount sent is below listingFee"
    listing: Listing = self.s_listings[_nftAddress][_tokenId]
    assert listing.status == 0, "Nft already listed"
    owner: address = ERC721(_nftAddress).ownerOf(_tokenId)
    assert owner == msg.sender, "Not owner"
    assert _price > 0, "Price must be above 0"
    assert ERC721(_nftAddress).getApproved(_tokenId) == self or ERC721(_nftAddress).isApprovedForAll(owner, msg.sender), "Not approved for marketplace"
    self.s_listings[_nftAddress][_tokenId] = Listing({price: _price, seller: msg.sender, status: 1})
    log NftListed(msg.sender, _nftAddress, _tokenId, _price)

@external
@payable
def buyNft(_nftAddress: address, _tokenId: uint256):
    """
    @notice Allow user to buy any NFT thanks to the NFT contract address and the token id
    @param _nftAddress Address of the NFT collection
    @param _tokenId Token id of the NFT item
    @dev emit an event NftBought when the NFT has been bought
    Check that the NFT has already been listed
    """
    listing: Listing = self.s_listings[_nftAddress][_tokenId]
    assert listing.status != 0, "MarketPlace: Listing doesn't exist"
    assert listing.status == 1, "MarketPlace: Token no longer for sale"
    assert msg.value >= listing.price, "Price not met"
    
    # Pay the seller
    seller: address = listing.seller
    fee: uint256 = listing.price*self.sellingFee/100
    send(seller, listing.price - fee)

    # Pay the leftover to buyer
    send(msg.sender, msg.value - listing.price)
    
    self.s_listings[_nftAddress][_tokenId].status = 2
    ERC721(_nftAddress).safeTransferFrom(listing.seller, msg.sender, _tokenId, b"")
    log NftBought(msg.sender, _nftAddress, _tokenId, listing.price)

@external
def cancelNftListing(_nftAddress: address, _tokenId: uint256):
    """
    @notice Allow user to cancel listing of any NFT thanks to the NFT contract address and the token id
    @param _nftAddress Address of the NFT collection
    @param _tokenId Token id of the NFT item
    @dev emit an event NftCanceled when the NFT has been canceled
    Check that the NFT belongs to the user
    Check that the NFT has already been listed
    """
    owner: address = ERC721(_nftAddress).ownerOf(_tokenId)
    assert owner == msg.sender, "Not owner"
    listing: Listing = self.s_listings[_nftAddress][_tokenId]
    assert listing.status != 2, "MarketPlace: Token already sold"
    assert listing.status == 1, "MarketPlace: Token not for sale (already cancel or doesn't exist)"
    self.s_listings[_nftAddress][_tokenId].status = 3
    log NftCanceled(msg.sender, _nftAddress, _tokenId)

@external
def updateNftListing(_nftAddress: address, _tokenId: uint256, _newPrice: uint256):
    """
    @notice Allow user to update listing of any NFT thanks to the NFT contract address and the token id
    @param _nftAddress Address of the NFT collection
    @param _tokenId Token id of the NFT item
    @param _newPrice New price the user wish to sell his NFT
    @dev emit an event NftListed when the NFT has been listed
    Check that the NFT belongs to the user
    Check that the NFT has already been listed
    """
    owner: address = ERC721(_nftAddress).ownerOf(_tokenId)
    assert owner == msg.sender, "Not owner"
    listing: Listing = self.s_listings[_nftAddress][_tokenId]
    assert listing.status == 1, "MarketPlace: Token not for sale (already sold, cancel or doesn't exist)"
    assert _newPrice > 0, "Price must be above 0"
    self.s_listings[_nftAddress][_tokenId].price = _newPrice
    log NftListed(msg.sender, _nftAddress, _tokenId, _newPrice)

@external
@view
def getListing(_nftAddress: address, _tokenId: uint256) -> Listing:
    """
    @notice Get the listing of any NFT thanks to the NFT contract address and the token id
    @param _nftAddress Address of the NFT collection
    @param _tokenId Token id of the NFT item
    @return listing Listing of the NFT
    """
    return self.s_listings[_nftAddress][_tokenId]

@external
def withdraw(_amount: uint256):
    assert msg.sender == self.owner, "MarketPlace: Only the owner can withdraw"
    send(self.owner, _amount)
