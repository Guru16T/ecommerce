from django.shortcuts import render, redirect
from django.http import HttpResponse
from .forms import RegisterForm, LoginForm, SellerAccountForm, SellerLoginForm, ProductForm, ProductImageForm, DetailsForm
from .models import SellerAccount, Product, User, Cart, Details, Order
# from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required

# Create your views here.

# Landing Page

def home(request, user_uuid=None):
    print(user_uuid)

    products = Product.objects.all()

    context= {
        'products': products
    }

    return render(request, 'home.html', context)

# User Auth

def register(request):
    form = RegisterForm()

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            messages.success(request, "Registeration Successful!")
            print("Register Successfully!")
            return redirect("ecom:login")
        else:
            print(form.errors)

    return render(request, 'user/register.html', {'form': form})

def login(request):
    form = LoginForm()

    user = User.objects.all()

    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            auth_login(request, form.user)
            messages.success(request, "Login Successful!")
            print("Login Successfully!")
            user_uuid = str(form.user.uuid)
            request.session["user_uuid"] = user_uuid
            return redirect("ecom:homeLogin", user_uuid=form.user.uuid)
        else:
            print(form.errors, "Login")

    context = {
        'user': user,
        'form': form,
    }

    return render(request, 'user/login.html',context)

def logout(request):
    auth_logout(request)
    return redirect('ecom:home')

# Seller Auth

def seller_register(request):
    form = SellerAccountForm()

    if request.method == 'POST':
        form = SellerAccountForm(request.POST, request.FILES)
        print(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Seller Register Successful!")
            print("Your Form Submitted")
            return redirect('ecom:seller_register')
        else:
            print(form.errors)
    else:
        print(form.errors)

    return render(request, 'seller/register.html', {'form': form})

def seller_login(request):
    form = SellerLoginForm()
    if request.method == 'POST':
        form = SellerLoginForm(request.POST)
        if form.is_valid():
            seller = form.seller

            if seller.status != 'Approved':
                messages.error(request, "Your account is not approved by admin.")
            else:
                seller_uuid = str(form.seller.seller_uuid)
                request.session['seller_uuid'] = seller_uuid
                messages.success(request, "Login Successful!")
                return redirect('ecom:dashboard', seller_uuid=seller_uuid)
        else:
            print(form.errors, "Form")
    else:
        print(form.errors, "Method")

    return render(request, 'seller/login.html', {'form': form})

def seller_logout(request):
    request.session.pop('seller_uuid', None)
    return redirect('ecom:home')

# Seller Dashboard

def dashboard(request, seller_uuid):

    products = Product.objects.filter(
        seller__seller_uuid=seller_uuid
    )

    products_count = products.count()

    active_products = Product.objects.filter(
        seller__seller_uuid=seller_uuid,
        status = True
    ).count()

    deactive_products = Product.objects.filter(
        seller__seller_uuid=seller_uuid,
        status = False
    ).count()

    context = {
        'products': products,
        'seller_uuid': seller_uuid,
        'products_count': products_count,
        'active_products': active_products,
        'deactive_products': deactive_products,
    }

    return render(request, 'seller/dashboard.html', context)


def products(request, seller_uuid):

    products = Product.objects.filter(
        seller__seller_uuid=seller_uuid
    )

    context = {
        'products': products,
        'seller_uuid': seller_uuid,
    }

    return render(request, 'seller/products.html', context)

# Seller Product CRUD

def add_product(request):
    form = ProductForm()
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            seller_uuid = request.session.get('seller_uuid')

            seller = SellerAccount.objects.get(
                seller_uuid=seller_uuid
            )

            product = form.save(commit=False)
            product.seller = seller
            product.save()
            messages.success(request, "Product Added Successful!")
            return redirect('ecom:add_product_img')
        else:
            print(form.errors)
    else:
        print(form.errors)

    return render(request, 'seller/add_product.html')

def add_product_img(request):

    seller_uuid = request.session.get('seller_uuid')

    product = Product.objects.filter(
        seller__seller_uuid=seller_uuid
    )

    form = ProductImageForm()

    if request.method == 'POST':
        form = ProductImageForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Image uploaded Successful!")
            return redirect('ecom:dashboard', seller_uuid=seller_uuid)
        else:
            print(form.errors)

    return render(request, 'seller/add_product_img.html', {'product': product})

def edit_product(request, prod_id):
    product = get_object_or_404(Product, product_uuid=prod_id)

    form = ProductForm()
    seller_uuid = request.session.get('seller_uuid')

    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)

        if form.is_valid():
            form.save()
            messages.success(request, "Product Updated!")
            return redirect('ecom:dashboard', seller_uuid=seller_uuid)
        else:
            print(form.errors)
        
    return render(request, 'seller/edit_product.html', {'product': product})

def view_product(request, prod_uuid):

    product = get_object_or_404(Product, product_uuid=prod_uuid)

    return render(request, 'seller/view_product.html', {'product': product})

def delete_product(request, prod_uuid):
    product = get_object_or_404(Product, product_uuid=prod_uuid)

    seller_uuid = request.session.get('seller_uuid')
    product.delete()
    messages.success(request, "Product Deleted!")

    return redirect('ecom:dashboard', seller_uuid=seller_uuid)

# Order

def orders(request, seller_uuid):
    return render(request, 'seller/orders.html', {'seller_uuid': seller_uuid})

# Cart

def add_to_cart(request, product_uuid):

    if not request.user.is_authenticated:
        messages.error(
            request,
            "Please Login First"
        )
        return redirect('ecom:login')

    product = get_object_or_404(
        Product,
        product_uuid=product_uuid
    )

    cart_item = Cart.objects.filter(
        user=request.user,
        product=product
    ).first()

    if cart_item:

        cart_item.quantity += 1
        cart_item.price = cart_item.quantity * cart_item.price
        cart_item.save()

        messages.success(
            request,
            "Cart quantity updated."
        )

    else:

        Cart.objects.create(
            user=request.user,
            product=product,
            quantity=1,
            price = product.price
        )

        messages.success(
            request,
            "Product added to cart."
        )

    return redirect('ecom:homeLogin', request.user.uuid)

def cart(request, user_uuid):
    cart_items = Cart.objects.filter(
        user=request.user
    )

    grand_total = sum(
        item.price for item in cart_items
    )

    context = {
        'cart_items': cart_items,
        'grand_total': grand_total,
    }

    return render(request, 'user/cart.html', context)

def increase_Cart_Qty(request, item_id):

    cart_item = Cart.objects.get(
        id = item_id,
        user = request.user
    )

    cart_item.quantity += 1
    cart_item.price = (
        cart_item.quantity *
        cart_item.product.price
    )

    cart_item.save()

    return redirect('ecom:cart', request.user.uuid)

def decrease_Cart_Qty(request, item_id):

    cart_item = Cart.objects.get(
        id = item_id,
        user = request.user
    )

    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.price = (
        cart_item.quantity *
        cart_item.product.price
    )

        cart_item.save()

    return redirect('ecom:cart', request.user.uuid)

def delete_Cart_Item(request, item_id):

    cart_item = Cart.objects.get(
        id = item_id,
        user = request.user
    )

    cart_item.delete()
    messages.success(request, "Item Removed from Cart")

    return redirect('ecom:cart', request.user.uuid)

# Details

def details(request):
    form = DetailsForm()

    if request.method == 'POST':
        form = DetailsForm(request.POST)
        if form.is_valid():
            details = form.save(commit=False)
            details.user = request.user
            details.save()
            messages.success(request, "Address updated!")
            return redirect('ecom:order')
        else:
            print(form.errors)

    return render(request, 'user/details.html')

def delete_detail(request, detail_id):
    
    user_detail = Details.objects.get(
        id = detail_id,
        user = request.user
    )

    user_detail.delete()
    messages.success(request, "Address Deleted!")

    return redirect('ecom:order')

# Order

def order(request):
    details = Details.objects.filter(
        user = request.user
    )

    cart_items = Cart.objects.filter(
        user = request.user
    )

    grand_total = sum(
        item.price for item in cart_items
    )

    context = {
        'details': details,
        'cart_items': cart_items,
        'grand_total': grand_total,
    }

    return render(request, 'user/order.html', context)