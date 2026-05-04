from .models import Category
from orders.models import Cart


def global_context(request):
    """Make categories and cart count available to all templates."""
    categories = Category.objects.filter(is_active=True)

    cart_count = 0
    if request.user.is_authenticated:
        try:
            cart = Cart.objects.get(user=request.user)
            cart_count = cart.total_items
        except Cart.DoesNotExist:
            pass
    else:
        session_key = request.session.session_key
        if session_key:
            try:
                cart = Cart.objects.get(session_key=session_key)
                cart_count = cart.total_items
            except Cart.DoesNotExist:
                pass

    return {
        'nav_categories': categories,
        'cart_count': cart_count,
    }
