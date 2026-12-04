from django.shortcuts import render, HttpResponse
from .models import Product
from django.db.models import Q

def store(request,category_slug=None):
    if category_slug!=None:
        product=Product.objects.filter(is_available=True,category__slug=category_slug)
        product_count=product.count()
    else:
        product=Product.objects.filter(is_available=True)
        product_count=product.count()
    context={'product':product,'product_count':product_count}
    return render(request,'store/store.html',context)
def productdetail(request):
    return render(request,'store/productdetail.html')

def product_detail(request,category_slug,product_slug):
    single_product=Product.objects.get(category__slug=category_slug,slug=product_slug)
    context={'single_product':single_product}
    return render(request,'store/productdetail.html',context)

def search(request):
    Keyword=request.GET.get('Keyword')
    if Keyword:
        product=Product.objects.filter(Q(description__icontains=Keyword)|Q( product_name__icontains=Keyword))
        context={'product':product}
        return render(request,'store/store.html',context)