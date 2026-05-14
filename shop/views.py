# Create your views here.
from django.shortcuts import render
from .models import Product

def home(request):
    # Fetching first 3 products for the carousel
    featured_products = Product.objects.all()[:3]
    return render(request, 'shop/home.html', {'featured': featured_products})

def product_list(request):
    products = Product.objects.all()
    return render(request, 'shop/product_list.html', {'products': products})

def about(request):
    return render(request, 'shop/about.html')

def contact(request):
    return render(request, 'shop/contact.html')