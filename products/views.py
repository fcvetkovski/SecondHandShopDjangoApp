from django.shortcuts import render, redirect
from .models import Product
from django.contrib.auth.decorators import login_required
from . import forms


def get_sorted_products(request, products):
    sort_by = request.GET.get('sort', '-date')  # Default sorting by date descending
    return products.order_by(sort_by)


# Create your views here.
def products_list(request):
    products = Product.objects.all().order_by('-date')
    products = get_sorted_products(request, products)
    return render(request, 'products/products_list.html', {'products': products})


def product_page(request, slug):
    product = Product.objects.get(slug=slug)
    return render(request, 'products/product_page.html', {'product': product})


@login_required(login_url='/users/login/')
def product_new(request):
    if request.method == 'POST':
        form = forms.CreateProduct(request.POST, request.FILES)
        if form.is_valid():
            newproduct = form.save(commit=False)
            newproduct.author = request.user
            newproduct.save()
            return redirect('products:list')
    else:
        form = forms.CreateProduct()
    return render(request, 'products/product_new.html', {'form': form})


def women_products(request):
    products = Product.objects.order_by('-date').filter(audience='Women')
    products = get_sorted_products(request, products)
    return render(request, 'products/women_products.html', {'products': products})


def men_products(request):
    products = Product.objects.order_by('-date').filter(audience='Men')
    products = get_sorted_products(request, products)
    return render(request, 'products/men_products.html', {'products': products})


def children_products(request):
    products = Product.objects.order_by('-date').filter(audience='Children')
    products = get_sorted_products(request, products)
    return render(request, 'products/children_products.html', {'products': products})


def women_clothing(request):
    products = Product.objects.order_by('-date').filter(audience='Women', category='Clothing')
    products = get_sorted_products(request, products)
    return render(request, 'products/women_clothing.html', {'products': products})


def women_accessories(request):
    products = Product.objects.order_by('-date').filter(audience='Women', category='Accessories')
    products = get_sorted_products(request, products)
    return render(request, 'products/women_accessories.html', {'products': products})


def women_shoes(request):
    products = Product.objects.order_by('-date').filter(audience='Women', category='Shoes')
    products = get_sorted_products(request, products)
    return render(request, 'products/women_shoes.html', {'products': products})


def men_clothing(request):
    products = Product.objects.order_by('-date').filter(audience='Men', category='Clothing')
    products = get_sorted_products(request, products)
    return render(request, 'products/men_clothing.html', {'products': products})


def men_accessories(request):
    products = Product.objects.order_by('-date').filter(audience='Men', category='Accessories')
    products = get_sorted_products(request, products)
    return render(request, 'products/men_accessories.html', {'products': products})


def men_shoes(request):
    products = Product.objects.order_by('-date').filter(audience='Men', category='Shoes')
    products = get_sorted_products(request, products)
    return render(request, 'products/men_shoes.html', {'products': products})


def children_clothing(request):
    products = Product.objects.order_by('-date').filter(audience='Children', category='Clothing')
    products = get_sorted_products(request, products)
    return render(request, 'products/children_clothing.html', {'products': products})


def children_accessories(request):
    products = Product.objects.order_by('-date').filter(audience='Children', category='Accessories')
    products = get_sorted_products(request, products)
    return render(request, 'products/children_accessories.html', {'products': products})


def children_shoes(request):
    products = Product.objects.order_by('-date').filter(audience='Children', category='Shoes')
    products = get_sorted_products(request, products)
    return render(request, 'products/children_shoes.html', {'products': products})
