from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from . import api_views

urlpatterns = [
    # Authentication
    path(
        'auth/token/',
        obtain_auth_token,
        name='api_token',
    ),

    # Stores
    path(
        'stores/',
        api_views.StoreListCreateView.as_view(),
        name='api_store_list',
    ),
    path(
        'stores/<int:pk>/',
        api_views.StoreDetailView.as_view(),
        name='api_store_detail',
    ),

    # Products (nested under store)
    path(
        'stores/<int:store_pk>/products/',
        api_views.ProductListCreateView.as_view(),
        name='api_product_list',
    ),
    path(
        'stores/<int:store_pk>/products/<int:pk>/',
        api_views.ProductDetailView.as_view(),
        name='api_product_detail',
    ),

    # Reviews (nested under store → product)
    path(
        'stores/<int:store_pk>/products/<int:product_pk>/reviews/',
        api_views.ReviewListView.as_view(),
        name='api_review_list',
    ),
]
