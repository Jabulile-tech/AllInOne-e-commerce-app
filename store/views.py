from decimal import Decimal
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction

from .models import Store, Product, Order, OrderItem, Review, CATEGORY_CHOICES
from .forms import StoreForm, ProductForm, ReviewForm
from .decorators import vendor_required, buyer_required
from . import cart as cart_utils
from .invoice import send_invoice
from functions.reddit import fetch_subreddit_posts


# ---------------------------------------------------------------------------
# Home
# ---------------------------------------------------------------------------

def home_view(request):
    products = (
        Product.objects
        .select_related('store')
        .order_by('-created_at')[:12]
    )
    return render(request, 'home.html', {
        'products': products,
        'cart_count': cart_utils.cart_item_count(request),
    })


# ---------------------------------------------------------------------------
# Vendor — Store management
# ---------------------------------------------------------------------------

@vendor_required
def vendor_dashboard(request):
    stores = (
        Store.objects
        .filter(vendor=request.user)
        .prefetch_related('products')
    )
    return render(request, 'store/vendor_dashboard.html', {
        'stores': stores,
    })


@vendor_required
def store_add(request):
    form = StoreForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        store = form.save(commit=False)
        store.vendor = request.user
        store.save()
        messages.success(request, f'Store "{store.name}" created.')
        return redirect('store:vendor_dashboard')
    return render(
        request, 'store/store_form.html',
        {'form': form, 'action': 'Create'},
    )


@vendor_required
def store_edit(request, pk):
    store = get_object_or_404(Store, pk=pk, vendor=request.user)
    form = StoreForm(request.POST or None, instance=store)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Store updated.')
        return redirect('store:vendor_dashboard')
    return render(
        request, 'store/store_form.html',
        {'form': form, 'action': 'Edit', 'store': store},
    )


@vendor_required
def store_delete(request, pk):
    store = get_object_or_404(Store, pk=pk, vendor=request.user)
    if request.method == 'POST':
        store.delete()
        messages.success(request, 'Store deleted.')
        return redirect('store:vendor_dashboard')
    return render(
        request,
        'store/store_confirm_delete.html',
        {'store': store},
    )


@vendor_required
def store_detail(request, pk):
    store = get_object_or_404(Store, pk=pk, vendor=request.user)
    products = store.products.all()
    return render(request, 'store/store_detail.html', {
        'store': store,
        'products': products,
    })


# ---------------------------------------------------------------------------
# Vendor — Product management
# ---------------------------------------------------------------------------

@vendor_required
def product_add(request, store_pk):
    store = get_object_or_404(Store, pk=store_pk, vendor=request.user)
    form = ProductForm(
        request.POST or None,
        request.FILES or None,
    )
    if request.method == 'POST' and form.is_valid():
        product = form.save(commit=False)
        product.store = store
        product.save()
        messages.success(request, f'Product "{product.name}" added.')
        return redirect('store:store_detail', pk=store.pk)
    return render(
        request, 'store/product_form.html',
        {'form': form, 'store': store, 'action': 'Add'},
    )


@vendor_required
def product_edit(request, pk):
    product = get_object_or_404(
        Product, pk=pk, store__vendor=request.user
    )
    form = ProductForm(
        request.POST or None,
        request.FILES or None,
        instance=product,
    )
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Product updated.')
        return redirect('store:store_detail', pk=product.store.pk)
    return render(
        request, 'store/product_form.html',
        {'form': form, 'action': 'Edit', 'product': product},
    )


@vendor_required
def product_delete(request, pk):
    product = get_object_or_404(
        Product, pk=pk, store__vendor=request.user
    )
    store_pk = product.store.pk
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted.')
        return redirect('store:store_detail', pk=store_pk)
    return render(
        request,
        'store/product_confirm_delete.html',
        {'product': product},
    )


# ---------------------------------------------------------------------------
# Buyer — Product browsing
# ---------------------------------------------------------------------------

def product_list(request):
    products = (
        Product.objects
        .select_related('store')
        .filter(stock__gt=0)
    )
    query = request.GET.get('q', '').strip()
    category = request.GET.get('cat', '').strip()
    if query:
        products = products.filter(name__icontains=query)
    if category:
        products = products.filter(category=category)
    category_label = dict(CATEGORY_CHOICES).get(category, '')
    return render(request, 'store/product_list.html', {
        'products': products,
        'query': query,
        'category': category,
        'category_label': category_label,
        'cart_count': cart_utils.cart_item_count(request),
    })


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    reviews = (
        product.reviews
        .select_related('reviewer')
        .order_by('-created_at')
    )
    user_review = None
    if request.user.is_authenticated:
        user_review = reviews.filter(reviewer=request.user).first()
    return render(request, 'store/product_detail.html', {
        'product': product,
        'reviews': reviews,
        'user_review': user_review,
        'cart_count': cart_utils.cart_item_count(request),
    })


# ---------------------------------------------------------------------------
# Buyer — Cart
# ---------------------------------------------------------------------------

@buyer_required
def cart_view(request):
    session_cart = cart_utils.get_cart(request)
    items = []
    total = Decimal('0.00')
    for product_id, qty in session_cart.items():
        try:
            product = Product.objects.get(pk=int(product_id))
            subtotal = product.price * qty
            items.append({
                'product': product,
                'quantity': qty,
                'subtotal': subtotal,
            })
            total += subtotal
        except Product.DoesNotExist:
            cart_utils.remove_from_cart(request, int(product_id))

    return render(request, 'store/cart.html', {
        'items': items,
        'total': total,
        'cart_count': cart_utils.cart_item_count(request),
    })


@buyer_required
def cart_add(request, pk):
    product = get_object_or_404(Product, pk=pk)
    try:
        qty = int(request.POST.get('quantity', 1))
    except (TypeError, ValueError):
        qty = 1
    cart_utils.add_to_cart(request, product.pk, qty)
    messages.success(request, f'"{product.name}" added to cart.')
    return redirect('store:cart')


@buyer_required
def cart_remove(request, pk):
    cart_utils.remove_from_cart(request, pk)
    return redirect('store:cart')


@buyer_required
def cart_update(request, pk):
    try:
        qty = int(request.POST.get('quantity', 1))
    except (TypeError, ValueError):
        qty = 1
    cart_utils.update_cart(request, pk, qty)
    return redirect('store:cart')


# ---------------------------------------------------------------------------
# Buyer — Checkout
# ---------------------------------------------------------------------------

@buyer_required
def checkout_view(request):
    session_cart = cart_utils.get_cart(request)
    if not session_cart:
        messages.warning(request, 'Your cart is empty.')
        return redirect('store:cart')

    items = []
    total = Decimal('0.00')
    errors = []

    for product_id, qty in session_cart.items():
        try:
            product = Product.objects.select_for_update().get(
                pk=int(product_id)
            )
            if product.stock < qty:
                errors.append(
                    f'Not enough stock for "{product.name}" '
                    f'(available: {product.stock}, requested: {qty}).'
                )
            else:
                subtotal = product.price * qty
                items.append({
                    'product': product,
                    'quantity': qty,
                    'subtotal': subtotal,
                })
                total += subtotal
        except Product.DoesNotExist:
            pass

    if request.method == 'POST':
        if errors:
            for e in errors:
                messages.error(request, e)
            return redirect('store:cart')

        with transaction.atomic():
            order = Order.objects.create(buyer=request.user, total=total)
            for item in items:
                p = item['product']
                OrderItem.objects.create(
                    order=order,
                    product=p,
                    product_name=p.name,
                    quantity=item['quantity'],
                    unit_price=p.price,
                )
                p.stock -= item['quantity']
                p.save()

        cart_utils.clear_cart(request)
        send_invoice(order, request)
        return redirect('store:order_success', pk=order.pk)

    return render(request, 'store/checkout.html', {
        'items': items,
        'total': total,
        'errors': errors,
        'cart_count': cart_utils.cart_item_count(request),
    })


@buyer_required
def order_success(request, pk):
    order = get_object_or_404(Order, pk=pk, buyer=request.user)
    return render(
        request, 'store/order_success.html', {'order': order}
    )


# ---------------------------------------------------------------------------
# Reviews
# ---------------------------------------------------------------------------

@buyer_required
def leave_review(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if Review.objects.filter(
        product=product, reviewer=request.user
    ).exists():
        messages.info(request, 'You have already reviewed this product.')
        return redirect('store:product_detail', pk=pk)

    verified = OrderItem.objects.filter(
        order__buyer=request.user,
        product=product,
    ).exists()

    form = ReviewForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        review = form.save(commit=False)
        review.product = product
        review.reviewer = request.user
        review.verified = verified
        review.save()
        messages.success(request, 'Your review has been submitted.')
        return redirect('store:product_detail', pk=pk)

    return render(request, 'store/review_form.html', {
        'form': form,
        'product': product,
        'verified': verified,
    })


# ---------------------------------------------------------------------------
# Reddit feed
# ---------------------------------------------------------------------------

SUBREDDIT = 'django'


def reddit_feed(request):
    posts = fetch_subreddit_posts(SUBREDDIT, limit=25)
    return render(request, 'store/reddit_feed.html', {
        'posts': posts,
        'subreddit': SUBREDDIT,
        'cart_count': cart_utils.cart_item_count(request),
    })
