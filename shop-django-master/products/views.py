from django.shortcuts import render
from .models import *

def home(request):
    return render(request, 'products/home.html', context={
        "products": Product.objects.all(),
        "categories": ProductCategory.objects.all()
    })

def products_by_category(request, category_id):
    category = ProductCategory.objects.get(id=category_id)
    products = Product.objects.filter(category=category)

    return render(request, 'products/products_by_category.html', context={
        "products": products,
        "category_name": category.name,
    })

def search(request):
    query = request.GET.get('q')

    products = Product.objects.filter(name__icontains=query) if query else Product.objects.none()
    categories = ProductCategory.objects.filter(name__icontains=query) if query else ProductCategory.objects.none()

    return render(request, 'products/search_results.html', {
        'query': query,
        'products': products,
        'categories': categories,
    })

