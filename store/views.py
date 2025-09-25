from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404
from .models import Product 
from category.models import Category

# Home page for store
def store(request,category_slug=None):
    categories =None
    products =None
    if category_slug != None:
        categories = get_object_or_404(Category, slug=category_slug)

        products = Product.objects.all().filter(category=categories , is_available=True)
        product_count =products.count()
    else:
        products =Product.objects.filter(is_available=True)
        product_count= products.count()
    context = {
        'products': products,
        'product_count': product_count
    }
    return render(request, 'store/store.html', context)

from django.shortcuts import render, get_object_or_404
from .models import Product
from category.models import Category

def product_detail(request, category_slug, product_slug):
    single_product = Product.objects.get(category__slug=category_slug, slug=product_slug)
    sizes = ["S", "M", "L", "XL"]  # added list of sizes
    context = {
        'single_product': single_product,
        'sizes': sizes,                # passed to template
    }
    return render(request, 'store/product_detail.html', context)


    # category = get_object_or_404(Category, slug=category_slug)
    # product = get_object_or_404(Product, category=category, slug=product_slug)

    # context = {
    #     'product': product,
    # }
    #return render(request, 'store/product_detail.html', context)