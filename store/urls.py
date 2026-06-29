from django.urls import path
from . import views

app_name = 'store'

urlpatterns = [
    # Vendor
    path('vendor/dashboard/', views.vendor_dashboard, name='vendor_dashboard'),
    path('vendor/stores/add/', views.store_add, name='store_add'),
    path('vendor/stores/<int:pk>/edit/', views.store_edit, name='store_edit'),
    path('vendor/stores/<int:pk>/delete/', views.store_delete,
         name='store_delete'),
    path('vendor/stores/<int:pk>/', views.store_detail, name='store_detail'),
    path('vendor/stores/<int:store_pk>/products/add/', views.product_add,
         name='product_add'),
    path('vendor/products/<int:pk>/edit/', views.product_edit,
         name='product_edit'),
    path('vendor/products/<int:pk>/delete/', views.product_delete,
         name='product_delete'),

    # Buyer — browse
    path('products/', views.product_list, name='product_list'),
    path('products/<int:pk>/', views.product_detail, name='product_detail'),

    # Buyer — cart
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<int:pk>/', views.cart_add, name='cart_add'),
    path('cart/remove/<int:pk>/', views.cart_remove, name='cart_remove'),
    path('cart/update/<int:pk>/', views.cart_update, name='cart_update'),

    # Buyer — checkout
    path('checkout/', views.checkout_view, name='checkout'),
    path('order/<int:pk>/success/', views.order_success, name='order_success'),

    # Reviews
    path('products/<int:pk>/review/', views.leave_review, name='leave_review'),

    # Reddit feed
    path('reddit/', views.reddit_feed, name='reddit_feed'),
]
