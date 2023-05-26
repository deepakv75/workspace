from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=255, blank=True)

class Nft(models.Model):
    id = models.BigAutoField(primary_key=True, blank=False)
    category_id = models.IntegerField(blank=True)
    name = models.CharField(max_length=255, blank=True)    
    description = models.CharField(max_length=255, blank=True)
    nft_image = models.FileField(upload_to='nft_images/')
    #created_at = models.DateTimeField(auto_now_add=True)  
    metadata = models.CharField(max_length=255, blank=True)  
    #image_url = models.CharField(max_length=255, blank=True)   
    address = models.CharField(max_length=255, blank=True)   
    owned = models.SmallIntegerField(default=1)         
    created = models.SmallIntegerField(default=1) 
    deleted = models.SmallIntegerField(default=0)         

class NftMarketPlace(models.Model):
    nft = models.ForeignKey(Nft, on_delete = models.CASCADE, blank=True)
    seller_address = models.CharField(max_length=255, blank=True)    
    buyer_address = models.CharField(max_length=255, blank=True)
    price = models.FloatField(blank=True)
    commission = models.FloatField(blank=True)
    status = models.IntegerField(blank=True)
    dot = models.DateTimeField(auto_now_add=True)      

class Addresses(models.Model):
    user = models.ForeignKey(User, related_name='addresses', on_delete = models.CASCADE, blank=True)
    address = models.CharField(max_length=255, blank=True)    
    pk_key = models.CharField(max_length=255, blank=True)    
    mnemonic = models.CharField(max_length=255, blank=True)    
