from django.urls import path
from . import views

app_name = 'ecom'

urlpatterns = [

    # Home
    path('', views.home, name="home"),
    path('<uuid:user_uuid>', views.home, name='homeLogin'),

    # User Auth
    path('login/', views.login, name="login"),
    path('register/', views.register, name="register"),
    path('logout/', views.logout, name="logout"),

    # Seller Auth
    path('seller_register/', views.seller_register, name="seller_register"),
    path('seller_login/', views.seller_login, name="seller_login"),
    path('seller_logout/', views.seller_logout, name="seller_logout"),

    # Seller Products CURD
    path('add_product/', views.add_product, name="add_product"),
    path('add_product_img/', views.add_product_img, name="add_product_img"),
    path('edit_product/<uuid:prod_id>', views.edit_product, name="edit_product"),
    path('view_product/<uuid:prod_uuid>', views.view_product, name="view_product"),
    path('delete_product/<uuid:prod_uuid>', views.delete_product, name="delete_product"),

    # Seller Products
    path('dashboard/<uuid:seller_uuid>', views.dashboard, name="dashboard"),
    path('products/<uuid:seller_uuid>', views.products, name="products"),
    path('orders/<uuid:seller_uuid>', views.orders, name="orders"),

    # Cart
    path('cart/<uuid:user_uuid>', views.cart, name="cart"),
    path('add_to_cart/<uuid:product_uuid>', views.add_to_cart, name="add_to_cart"),
    path('decrease_cart_qty/<int:item_id>', views.decrease_Cart_Qty, name="decrease_cart_qty"),
    path('increase_cart_qty/<int:item_id>', views.increase_Cart_Qty, name="increase_cart_qty"),
    path('delete_cart_item/<int:item_id>', views.delete_Cart_Item, name="delete_cart_item"),

    # Details
    path('details/', views.details, name="details"),
    path('delete_detail/<int:detail_id>', views.delete_detail, name="delete_detail"),

    # Order
    path('order/', views.order, name="order"),
]