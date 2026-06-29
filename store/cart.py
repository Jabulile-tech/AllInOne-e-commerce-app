"""Session-based shopping cart helpers."""

CART_SESSION_KEY = 'cart'


def get_cart(request) -> dict:
    return request.session.get(CART_SESSION_KEY, {})


def save_cart(request, cart: dict):
    request.session[CART_SESSION_KEY] = cart
    request.session.modified = True


def add_to_cart(request, product_id: int, quantity: int = 1):
    cart = get_cart(request)
    key = str(product_id)
    cart[key] = cart.get(key, 0) + max(quantity, 1)
    save_cart(request, cart)


def remove_from_cart(request, product_id: int):
    cart = get_cart(request)
    cart.pop(str(product_id), None)
    save_cart(request, cart)


def update_cart(request, product_id: int, quantity: int):
    cart = get_cart(request)
    if quantity < 1:
        cart.pop(str(product_id), None)
    else:
        cart[str(product_id)] = quantity
    save_cart(request, cart)


def clear_cart(request):
    request.session[CART_SESSION_KEY] = {}
    request.session.modified = True


def cart_item_count(request) -> int:
    return sum(get_cart(request).values())
