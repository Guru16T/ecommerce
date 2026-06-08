from django import forms
# from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.contrib.auth import authenticate
import re
from .models import SellerAccount, Product, ProductImage, User, Details

class RegisterForm(forms.ModelForm):

    username = forms.CharField(label="Username", max_length=100, required=True)
    email = forms.EmailField(label="Email", max_length=100, required=True)
    password = forms.CharField(label="Password", max_length=100, required=True)
    confirm_password = forms.CharField(label="Confirm Password", max_length=100, required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password"]

    def clean_username(self):
        username = self.cleaned_data.get("username")

        if User.objects.filter(username=username).exists():
            raise ValidationError("Username Already Exists")

        if len(username) < 4:
            raise ValidationError("Username Must be Contain 4 Letters")
        
        if not re.match(r'^[a-zA-Z0-9_]+$', username):
            raise ValidationError("Username Can Only Contain Letters, Number and Underscore")
        
        return username
    
    def clean_email(self):
        email = self.cleaned_data.get("email")

        if User.objects.filter(email=email).exists():
            raise ValidationError("Email Already Exists")
        
        if not email.endswith('@gmail.com'):
            raise ValidationError("Only Google Accounts are Allowed")
        
        return email
    
    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password and confirm_password and password != confirm_password:
            raise ValidationError("Password Does Not Match")
        
        return cleaned_data
    
class LoginForm(forms.Form):

    username = forms.CharField(label="Username", max_length=100, required=True)
    password = forms.CharField(label="Password", max_length=100, required=True)
    
    class Meta:
        model = User
        fields = ["username", "password"]

    def clean(self):
        cleaned_data = super().clean()

        username = cleaned_data.get("username")
        password = cleaned_data.get("password")

        if username and password:
            self.user = authenticate(username=username, password=password)

            if self.user is None:
                raise forms.ValidationError("Invalid Email or Password")
            
        return cleaned_data

class SellerAccountForm(forms.ModelForm):

    email = forms.EmailField(label="Email", max_length=100, required=True)
    aadhar_no = forms.CharField(label="Aadhar No", max_length=12, required=True)
    mobile_no = forms.CharField(label="Mobile No", max_length=15, required=True)
    password = forms.CharField(max_length=100, widget=forms.PasswordInput)
    confirm_password = forms.CharField(max_length=100, widget=forms.PasswordInput)

    class Meta:
        model = SellerAccount
        fields = ["username", "email", "password", "store_name", "store_desc", "profile_pic", "store_category", "address", "aadhar_no", "aadhar_pic", "mobile_no"]


    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError("Password Does Not Match")
        
        return cleaned_data
    
    def clean(self):
        cleaned_data = super().clean()

        email = cleaned_data.get("email")
        aadhar_no = cleaned_data.get("aadhar_no")
        mobile_no = cleaned_data.get("mobile_no")

        if SellerAccount.objects.filter(
            email=email,
            aadhar_no=aadhar_no,
            mobile_no=mobile_no
        ).exists():
            raise forms.ValidationError(
                "Seller Account Already Exists"
            )

        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password:
            raise forms.ValidationError(
                "Password Does Not Match"
            )

        return cleaned_data

class SellerLoginForm(forms.Form):

    email = forms.EmailField()
    password = forms.CharField(label="Password", max_length=100, required=True)

    class Meta:
        model = SellerAccount
        fields = ["email", "password"]

    def clean(self):
        cleaned_data = super().clean()

        email = cleaned_data.get("email")
        password = cleaned_data.get("password")

        seller = SellerAccount.objects.filter(
            email=email,
            password=password
        ).first()

        if seller is None:
            raise forms.ValidationError("Invalid Seller Account")

        self.seller = seller

        return cleaned_data
    
class ProductForm(forms.ModelForm):

    class Meta:
        model = Product
        fields = ["product_name", "desc", "category", "brand", "price", "discount_price", "stock", "status"]

class ProductImageForm(forms.ModelForm):

    class Meta:
        model = ProductImage
        fields = ["product", "image"]

class DetailsForm(forms.ModelForm):

    class Meta:
        model = Details
        fields = ["name", "address", "state", "city", "pincode", "phone"]