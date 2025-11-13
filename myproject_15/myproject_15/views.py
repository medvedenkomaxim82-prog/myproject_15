from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.contrib.auth.models import User
from .models import Product, Basket

def home(request):
    products = Product.objects.all()
    return render(request, 'shop/home.html', {'products': products})


@login_required
def add_to_cart(request, product_id):
    product = Product.objects.get(id=product_id)
    basket_item, created = Basket.objects.get_or_create(user=request.user, product=product)

    # якщо товар вже є у кошику — збільшуємо кількість
    if not created:
        basket_item.count += 1
        basket_item.save()

    return redirect('cart')


@login_required
def cart_view(request):
    cart_items = Basket.objects.filter(user=request.user)
    total = sum(item.product.price * item.count for item in cart_items)
    return render(request, 'shop/cart.html', {'cart_items': cart_items, 'total': total})


@login_required
def send_email_view(request):
    send_mail(
        subject='Дякуємо за покупку!',
        message='Ваше замовлення прийнято. Гарного дня!',
        from_email='store@example.com',
        recipient_list=[request.user.email],
    )
    return render(request, 'shop/email_sent.html')
