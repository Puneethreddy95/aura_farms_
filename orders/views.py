from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from products.models import Product
from .models import Cart, CartItem, Order, OrderItem, Wishlist
from .email_utils import send_order_confirmation_email
from .qr_utils import generate_upi_qr


def _get_or_create_cart(request):
    """Get or create a cart for the current user/session."""
    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(user=request.user)
        return cart

    if not request.session.session_key:
        request.session.create()

    cart, created = Cart.objects.get_or_create(session_key=request.session.session_key)
    return cart


def cart_view(request):
    cart = _get_or_create_cart(request)
    context = {
        'cart': cart,
        'cart_items': cart.items.select_related('product').all(),
    }
    return render(request, 'orders/cart.html', context)


@require_POST
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_active=True)
    cart = _get_or_create_cart(request)
    weight = request.POST.get('weight', '1')
    quantity = int(request.POST.get('quantity', 1))

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        weight=weight,
        defaults={'quantity': quantity}
    )

    if not created:
        cart_item.quantity += quantity
        cart_item.save()

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'cart_count': cart.total_items,
            'message': f'{product.name} added to cart!'
        })

    messages.success(request, f'{product.name} has been added to your cart!')
    return redirect('cart')


@require_POST
def update_cart(request, item_id):
    cart = _get_or_create_cart(request)
    item = get_object_or_404(CartItem, id=item_id, cart=cart)
    quantity = int(request.POST.get('quantity', 1))

    if quantity > 0:
        item.quantity = quantity
        item.save()
    else:
        item.delete()

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'cart_count': cart.total_items,
            'cart_total': str(cart.total_price),
            'item_subtotal': str(item.subtotal) if quantity > 0 else '0',
        })

    return redirect('cart')


@require_POST
def remove_from_cart(request, item_id):
    cart = _get_or_create_cart(request)
    item = get_object_or_404(CartItem, id=item_id, cart=cart)
    product_name = item.product.name
    item.delete()

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'cart_count': cart.total_items,
            'cart_total': str(cart.total_price),
        })

    messages.success(request, f'{product_name} has been removed from your cart.')
    return redirect('cart')


def checkout(request):
    cart = _get_or_create_cart(request)
    cart_items = cart.items.select_related('product').all()

    if not cart_items:
        messages.warning(request, 'Your cart is empty.')
        return redirect('product_list')

    # Pre-fill form with profile data if logged in
    initial_data = {}
    if request.user.is_authenticated:
        user = request.user
        initial_data = {
            'full_name': f'{user.first_name} {user.last_name}'.strip() or user.username,
            'email': user.email,
        }
        if hasattr(user, 'profile'):
            profile = user.profile
            initial_data.update({
                'phone': profile.phone,
                'address': profile.address,
                'city': profile.city,
                'state': profile.state,
                'pincode': profile.pincode,
            })

    context = {
        'cart': cart,
        'cart_items': cart_items,
        'initial_data': initial_data,
    }
    return render(request, 'orders/checkout.html', context)


@require_POST
def place_order(request):
    cart = _get_or_create_cart(request)
    cart_items = cart.items.select_related('product').all()

    if not cart_items:
        messages.error(request, 'Your cart is empty.')
        return redirect('product_list')

    payment_method = request.POST.get('payment_method', 'cod')

    # Create order
    order = Order(
        user=request.user if request.user.is_authenticated else None,
        full_name=request.POST.get('full_name'),
        email=request.POST.get('email'),
        phone=request.POST.get('phone'),
        address=request.POST.get('address'),
        city=request.POST.get('city'),
        state=request.POST.get('state'),
        pincode=request.POST.get('pincode'),
        payment_method=payment_method,
        payment_status='pending',
        notes=request.POST.get('notes', ''),
        total_amount=cart.total_price,
    )
    order.save()

    # Create order items
    for cart_item in cart_items:
        OrderItem.objects.create(
            order=order,
            product=cart_item.product,
            product_name=cart_item.product.name,
            quantity=cart_item.quantity,
            weight=cart_item.weight,
            price=cart_item.product.price,
        )

    # Clear cart
    cart_items.delete()

    # Send confirmation email
    send_order_confirmation_email(order)

    messages.success(request, f'Order {order.order_number} placed successfully!')

    # Redirect to UPI payment page if UPI selected
    if payment_method == 'upi':
        return redirect('upi_payment', order_number=order.order_number)

    return redirect('order_confirmation', order_number=order.order_number)


def upi_payment(request, order_number):
    """UPI payment page with QR code."""
    order = get_object_or_404(Order, order_number=order_number)
    qr_code = generate_upi_qr(order.upi_payment_link)

    context = {
        'order': order,
        'qr_code': qr_code,
        'upi_link': order.upi_payment_link,
    }
    return render(request, 'orders/upi_payment.html', context)


@require_POST
def confirm_upi_payment(request, order_number):
    """Confirm UPI payment with transaction ID."""
    order = get_object_or_404(Order, order_number=order_number)
    transaction_id = request.POST.get('transaction_id', '').strip()

    if transaction_id:
        order.upi_transaction_id = transaction_id
        order.payment_status = 'paid'
        order.status = 'confirmed'
        order.save()
        messages.success(request, 'Payment confirmed! Your order is being processed.')
    else:
        messages.error(request, 'Please enter a valid UPI transaction ID.')
        return redirect('upi_payment', order_number=order_number)

    return redirect('order_confirmation', order_number=order.order_number)


def order_confirmation(request, order_number):
    order = get_object_or_404(Order, order_number=order_number)
    context = {
        'order': order,
        'order_items': order.items.all(),
    }
    return render(request, 'orders/order_confirmation.html', context)


@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'orders/order_history.html', {'orders': orders})


@login_required
def order_detail(request, order_number):
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    context = {
        'order': order,
        'order_items': order.items.all(),
    }
    return render(request, 'orders/order_detail.html', context)


def order_invoice(request, order_number):
    """Printable invoice page."""
    order = get_object_or_404(Order, order_number=order_number)
    context = {
        'order': order,
        'order_items': order.items.all(),
    }
    return render(request, 'orders/invoice.html', context)


# ============ WISHLIST ============

@login_required
@require_POST
def toggle_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    wishlist_item = Wishlist.objects.filter(user=request.user, product=product)

    if wishlist_item.exists():
        wishlist_item.delete()
        added = False
        msg = f'{product.name} removed from wishlist'
    else:
        Wishlist.objects.create(user=request.user, product=product)
        added = True
        msg = f'{product.name} added to wishlist!'

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'success': True, 'added': added, 'message': msg})

    messages.success(request, msg)
    return redirect('product_detail', slug=product.slug)


@login_required
def wishlist_view(request):
    items = Wishlist.objects.filter(user=request.user).select_related('product', 'product__category')
    return render(request, 'orders/wishlist.html', {'wishlist_items': items})
