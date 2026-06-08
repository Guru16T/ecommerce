from django.db import models
import uuid
from django.contrib.auth.models import AbstractUser

# Create your models here.

class User(AbstractUser):
    uuid = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True
    )

class SellerAccount(models.Model):

    Categorys = (
        ('Electronics', 'Electronics'),
        ('Mobiles', 'Mobiles'),
        ('Computers', 'Computers'),
        ('Fashion', 'Fashion'),
        ('Men Clothing', 'Men Clothing'),
        ('Women Clothing', 'Women Clothing'),
        ('Kids Clothing', 'Kids Clothing'),
        ('Footwear', 'Footwear'),
        ('Bags', 'Bags'),
        ('Watches', 'Watches'),
        ('Beauty', 'Beauty'),
        ('Health', 'Health'),
        ('Books', 'Books'),
        ('Sports', 'Sports'),
        ('Toys', 'Toys'),
        ('Home & Kitchen', 'Home & Kitchen'),
        ('Furniture', 'Furniture'),
        ('Baby Products', 'Baby Products'),
        ('Gaming', 'Gaming'),
        ('Office Supplies', 'Office Supplies'),
        ('Others', 'Others'),
    )

    seller_uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField(max_length=100, unique=True)
    password = models.CharField(max_length=100)
    store_name = models.CharField(max_length=100)
    store_desc = models.TextField()
    profile_pic = models.ImageField(null=False, blank=False, upload_to='sellerProfile/')
    store_category = models.CharField(max_length=100, choices=Categorys)
    address = models.TextField()
    aadhar_no = models.CharField(max_length=12)
    aadhar_pic = models.ImageField(null=True, blank=True, upload_to='sellerRecord/')
    mobile_no = models.CharField(max_length=15)
    store_status = models.BooleanField(default=False)
    status = models.CharField(
    max_length=20,
    choices=[
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected')
    ],
    default='Pending'
)
    create_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.store_name

class Product(models.Model):

    CATEGORIES = (
        ('Electronics', 'Electronics'),
        ('Mobiles', 'Mobiles'),
        ('Computers', 'Computers'),
        ('Fashion', 'Fashion'),
        ('Men Clothing', 'Men Clothing'),
        ('Women Clothing', 'Women Clothing'),
        ('Kids Clothing', 'Kids Clothing'),
        ('Footwear', 'Footwear'),
        ('Bags', 'Bags'),
        ('Watches', 'Watches'),
        ('Beauty', 'Beauty'),
        ('Health', 'Health'),
        ('Books', 'Books'),
        ('Sports', 'Sports'),
        ('Toys', 'Toys'),
        ('Home & Kitchen', 'Home & Kitchen'),
        ('Furniture', 'Furniture'),
        ('Baby Products', 'Baby Products'),
        ('Gaming', 'Gaming'),
        ('Office Supplies', 'Office Supplies'),
        ('Others', 'Others'),
    )

    product_uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    product_name = models.CharField(max_length=100)
    desc = models.TextField()
    category = models.CharField(max_length=100, choices=CATEGORIES)
    status = models.BooleanField(default=False)
    stock = models.PositiveIntegerField()
    brand = models.CharField(max_length=100)
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    discount_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )
    
    rating = models.DecimalField(
        max_digits=2,
        decimal_places=1,
        default=0.0
    )
    total_reviews = models.PositiveIntegerField(default=0)
    seller = models.ForeignKey(
        SellerAccount,
        on_delete=models.CASCADE
    )
    
    create_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.product_name

class ProductImage(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='images'
    )

    image = models.ImageField(
        upload_to='products/'
    )

class Cart(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField(default=0)

    price = models.PositiveIntegerField(default=0)
    
    create_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

class Details(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    state = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    pincode = models.IntegerField()
    phone = models.IntegerField()
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

class Order(models.Model):
    cart_items = models.ForeignKey(
        Cart,
        on_delete=models.SET_NULL,
        null=True,
    )

    details = models.ForeignKey(
        Details,
        on_delete=models.CASCADE
    )