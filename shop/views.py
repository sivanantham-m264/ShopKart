import json
from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout

from .models import *
from .forms import CustomUserForm


def home(request):
    products = Product.objects.filter(trending=1)
    return render(request, "Shop/index.html", {"products": products})


# ================= CART =================

def cart_page(request):
    if request.user.is_authenticated:
        cart = Cart.objects.filter(user=request.user)
        return render(request, "Shop/cart.html", {"cart": cart})
    return redirect("/")


def remove_cart(request, cid):
    cartitem = Cart.objects.get(id=cid)
    cartitem.delete()
    messages.success(request, "Item removed from cart.")
    return redirect("/cart")


def add_to_cart(request):
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':

        if not request.user.is_authenticated:
            return JsonResponse(
                {'status': 'Please Login to Add Cart'},
                status=200
            )

        data = json.loads(request.body)

        product_id = data.get('pid')
        product_quantity = int(data.get('product_qty'))

        try:
            product = Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            return JsonResponse(
                {'status': 'Product Not Found'},
                status=404
            )

        if Cart.objects.filter(user=request.user, product=product).exists():
            return JsonResponse(
                {'status': 'Product Already in Cart'},
                status=200
            )

        if product.quantity >= product_quantity:

            Cart.objects.create(
                user=request.user,
                product=product,
                product_quantity=product_quantity
            )

            return JsonResponse(
                {'status': 'Product Added to Cart Successfully'},
                status=200
            )

        return JsonResponse(
            {'status': f'Only {product.quantity} item(s) available'},
            status=200
        )

    return JsonResponse({'status': 'Invalid Access'}, status=400)


# ================= FAVOURITE =================

def fav_page(request):
    if request.user.is_authenticated:
        fav = Favourite.objects.filter(user=request.user)
        return render(request, "Shop/fav.html", {"fav": fav})

    return redirect("/login")


def add_to_fav(request):
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':

        if not request.user.is_authenticated:
            return JsonResponse(
                {'status': 'Please Login to Add Favourite'},
                status=200
            )

        data = json.loads(request.body)
        product_id = data.get('pid')

        if Favourite.objects.filter(
                user=request.user,
                product_id=product_id).exists():

            return JsonResponse(
                {'status': 'Product Already in Favourite'},
                status=200
            )

        Favourite.objects.create(
            user=request.user,
            product_id=product_id
        )

        return JsonResponse(
            {'status': 'Product Added to Favourite'},
            status=200
        )

    return JsonResponse({'status': 'Invalid Access'}, status=400)
def remove_fav(request, fid):
    favitem = Favourite.objects.get(id=fid)

    if favitem.user == request.user:
        favitem.delete()
        messages.success(request, "Item Removed From Favourite")

    return redirect("/fav")


# ================= LOGIN =================

def login_page(request):
    if request.user.is_authenticated:
        return redirect("/")

    if request.method == 'POST':
        name = request.POST.get('username')
        pwd = request.POST.get('password')

        user = authenticate(request, username=name, password=pwd)

        if user is not None:
            login(request, user)
            messages.success(request, "Logged in Successfully")
            return redirect("/")
        else:
            messages.error(request, "Invalid User Name or Password")
            return redirect("/login")

    return render(request, "Shop/login.html")


def logout_page(request):
    if request.user.is_authenticated:
        logout(request)
        messages.success(request, "Logged out Successfully")

    return redirect("/")


# ================= REGISTER =================

def register(request):
    form = CustomUserForm()

    if request.method == 'POST':
        form = CustomUserForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Registration Successful! You can login now."
            )
            return redirect('/login')

    return render(request, "Shop/register.html", {'form': form})


# ================= CATEGORY =================

def collections(request):
    catagory = Catagory.objects.filter(status=0)
    return render(
        request,
        "Shop/collections.html",
        {"catagory": catagory}
    )


def collectionsview(request, name):
    if Catagory.objects.filter(name=name, status=0):

        products = Product.objects.filter(Category__name=name)

        return render(
            request,
            "Shop/products/index.html",
            {
                "products": products,
                "Category_name": name
            }
        )

    messages.warning(request, "No Such Category Found")
    return redirect('collections')


# ================= PRODUCT =================

def product_details(request, cname, pname):

    if Catagory.objects.filter(name=cname, status=0):

        if Product.objects.filter(name=pname, status=0):

            products = Product.objects.filter(
                name=pname,
                status=0
            ).first()

            return render(
                request,
                "Shop/products/product_details.html",
                {"products": products}
            )

        messages.error(request, "No Such Product Found")
        return redirect('collections')

    messages.error(request, "No Such Category Found")
    return redirect('collections')