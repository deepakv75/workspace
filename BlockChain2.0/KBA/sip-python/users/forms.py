from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.contrib.auth.models import User
from .models import Nft, NftMarketPlace


class UserRegistrationForm(UserCreationForm):
    username = forms.CharField(max_length=150, error_messages = {
                 'required':"Please Enter your Username"
                 })
    first_name = forms.CharField(max_length=102, error_messages = {
                 'required':"Please Enter your First Name"
                 })
    last_name = forms.CharField(max_length=101, error_messages = {
                 'required':"Please Enter your Last name"
                 })
    email = forms.EmailField(max_length = 254, error_messages = {
                 'required':"Please Enter your Email"
                 })
    password1 = forms.CharField(error_messages = {
                 'required':"Please Enter your password"
                 })
    
    password2 = forms.CharField(error_messages = {
                 'required':"Please Enter your confrim password"
                 })


    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

class UserProfileForm(UserChangeForm):
    # Feel free to add the password validation field as on UserCreationForm
    username = forms.CharField(max_length=150, error_messages = {
                 'required':"Please Enter your Username"
                 })
    first_name = forms.CharField(max_length=102, error_messages = {
                 'required':"Please Enter your First Name"
                 })
    last_name = forms.CharField(max_length=101, error_messages = {
                 'required':"Please Enter your Last name"
                 })
    email = forms.EmailField(max_length = 254, error_messages = {
                 'required':"Please Enter your Email"
                 })
    password1 = forms.CharField(required=False)
    
    password2 = forms.CharField(required=False)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

    def save(self, commit=True):
        user = super(UserProfileForm, self).save(commit=False)
        password = self.cleaned_data["password"]
        if password:
            user.set_password(password)
        if commit:
            user.save()
        return user
    

class NftForm(forms.ModelForm):
    name = forms.CharField(required=True)         
    description = forms.CharField(required=True)
    nft_image = forms.FileField(required=True)
    owned = forms.IntegerField(required=False)         
    created = forms.IntegerField(required=False)
    deleted = forms.IntegerField(required=False)

    class Meta:
        model = Nft
        fields = ['category_id', 'name', 'description', 'nft_image', 'metadata',  'address', 'owned', 'created', 'deleted']

class NftMarketPlaceForm(forms.ModelForm):
    nft_id = forms.IntegerField(required=False)
    seller_address = forms.CharField(required=False)    
    buyer_address = forms.CharField(required=False)
    price = forms.FloatField(required=False)
    commission = forms.FloatField(required=False)
    status = forms.IntegerField(required=False)
    #dot = forms.DateTimeField(required=False) 

    class Meta:
        model = NftMarketPlace
        fields = ['nft_id', 'seller_address', 'buyer_address', 'price', 'commission',  'status']        