from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, HttpResponseForbidden
from .models import Product
from .form import ProductForm
from django.contrib.auth.decorators import login_required
from .form import SearchForm
from django.db.models import Q



# Create your views here.

def home(request):
    if request.method == 'GET':
     return render(request, 'home.html')

def product_list(request):
    product = Product.objects.all()
    if request.method == 'GET':
        forms = SearchForm(request.GET)
        search = request.GET.get('search')
        category = request.GET.get('category')
        price = request.GET.get('price')
        tags = request.GET.getlist('tags')
        if category:
            product = product.filter(category=category)
        if search:
            product = product.filter(Q(name__icontains=search) | Q(description__icontains=search))
        if price:
            if price == '1':
                product = product.filter(price__lte=100)
            elif price == '2':
                product = product.filter(price__gte=100)
        if tags:
            product = product.filter(tag__in=tags)
        return render(request, 'products/product_list.html', context={'product': product, 'form': forms})


def product_detail(request,product_id):
    if request.method == 'GET':
        product = Product.objects.get(id=product_id)
        return render(request, 'products/product_detail.html', context={'product': product})

@login_required(login_url="/login/")
def product_create(request):
    if request.method == 'GET':
        form = ProductForm()
        return render(request, 'products/product_create.html', context={'form': form})
    elif request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save(commit=False)
            product.user = request.user 
            product.save()              
            return redirect('product_list')
        else:
            return HttpResponse("Invalid data submitted.")


@login_required(login_url="/login/")
def product_update(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    if product.user != request.user:
        return HttpResponseForbidden("Вы не можете редактировать чужой товар!")

    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm(instance=product)
    
    return render(request, 'products/product_update.html', {'form': form, 'product': product})

@login_required(login_url="/login/")
def product_delete(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if product.user != request.user:
        return HttpResponseForbidden("Вы не можете удалить чужой товар!")

    if request.method == 'POST':
        product.delete()
        return redirect('product_list')
        
    return render(request, 'products/product_confirm_delete.html', {'product': product})

