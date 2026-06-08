from django.urls import reverse
from django.shortcuts import redirect

class RedirectAuthenticateUserMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, requset):
        if requset.user.is_authenticated:

            path_to_redirect = [reverse('ecom:login'), reverse('ecom:register')]

            if requset.path in path_to_redirect:
                return redirect('ecom:home')
            
        response = self.get_response(requset)
        return response
    
class RedirectAuthenticateSellerMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        
        path_to_redirect = [reverse('ecom:add_product'), reverse('ecom:add_product_img')]

        if request.path in path_to_redirect:

            seller_uuid = request.session.get('seller_uuid')

            if not seller_uuid:
                return redirect('ecom:home')
            
        response = self.get_response(request)
        return response

class RedirectAreaSellerMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        path_to_redirect = [reverse('ecom:seller_login'), reverse('ecom:seller_register'), reverse('ecom:login'), reverse('ecom:register')]

        if request.path in path_to_redirect:

            seller_uuid = request.session.get('seller_uuid')
            
            if seller_uuid:
                return redirect('ecom:dashboard', seller_uuid=seller_uuid)
            
        response = self.get_response(request)
        return response