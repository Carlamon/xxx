from django.shortcuts import render,get_object_or_404
from .models import Category,Product

# Create your views here.



def index(request):
    return render(request,'products/index.html')



def cart(request):
    return render(request,'products/cart.html')



def catalog(request):
    products = Product.objects.all()
    context = {
        'products':products,
    }
    return render(request,'products/catalog.html',context)


def category_filter(request,pk):
    category = get_object_or_404(Category,pk=pk)
    products = Product.objects.filter(category=category)
    context = {
        'products':products,
    }

    return render(request,'products/catalog.html',context)
