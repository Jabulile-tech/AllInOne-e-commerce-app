from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django.shortcuts import get_object_or_404

from .models import Store, Product
from .serializers import StoreSerializer, ProductSerializer, ReviewSerializer
from .api_permissions import IsVendor, IsStoreOwner


# ---------------------------------------------------------------------------
# Stores
# ---------------------------------------------------------------------------

class StoreListCreateView(APIView):
    """
    GET  /api/stores/  — list all stores (public)
    POST /api/stores/  — create a store (vendor auth required)
    """

    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsVendor()]
        return [IsAuthenticatedOrReadOnly()]

    def get(self, request):
        stores = Store.objects.select_related('vendor').all()
        serializer = StoreSerializer(stores, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StoreSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(vendor=request.user)
            return Response(
                serializer.data, status=status.HTTP_201_CREATED
            )
        return Response(
            serializer.errors, status=status.HTTP_400_BAD_REQUEST
        )


class StoreDetailView(APIView):
    """
    GET    /api/stores/<pk>/  — retrieve a store (public)
    PUT    /api/stores/<pk>/  — update a store (vendor owner)
    DELETE /api/stores/<pk>/  — delete a store (vendor owner)
    """

    def get_permissions(self):
        if self.request.method in ('PUT', 'PATCH', 'DELETE'):
            return [IsVendor(), IsStoreOwner()]
        return [IsAuthenticatedOrReadOnly()]

    def _get_store(self, pk, request):
        store = get_object_or_404(Store, pk=pk)
        if request.method in ('PUT', 'PATCH', 'DELETE'):
            self.check_object_permissions(request, store)
        return store

    def get(self, request, pk):
        store = get_object_or_404(Store, pk=pk)
        serializer = StoreSerializer(store)
        return Response(serializer.data)

    def put(self, request, pk):
        store = self._get_store(pk, request)
        serializer = StoreSerializer(store, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(
            serializer.errors, status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        store = self._get_store(pk, request)
        store.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ---------------------------------------------------------------------------
# Products
# ---------------------------------------------------------------------------

class ProductListCreateView(APIView):
    """
    GET  /api/stores/<store_pk>/products/  — list products in store (public)
    POST /api/stores/<store_pk>/products/  — add product (vendor owner)
    """

    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsVendor(), IsStoreOwner()]
        return [IsAuthenticatedOrReadOnly()]

    def _get_store(self, store_pk, request):
        store = get_object_or_404(Store, pk=store_pk)
        if request.method == 'POST':
            self.check_object_permissions(request, store)
        return store

    def get(self, request, store_pk):
        store = get_object_or_404(Store, pk=store_pk)
        products = store.products.all()
        serializer = ProductSerializer(
            products, many=True, context={'request': request}
        )
        return Response(serializer.data)

    def post(self, request, store_pk):
        store = self._get_store(store_pk, request)
        serializer = ProductSerializer(
            data=request.data, context={'request': request}
        )
        if serializer.is_valid():
            serializer.save(store=store)
            return Response(
                serializer.data, status=status.HTTP_201_CREATED
            )
        return Response(
            serializer.errors, status=status.HTTP_400_BAD_REQUEST
        )


class ProductDetailView(APIView):
    """
    GET    /api/stores/<store_pk>/products/<pk>/  — retrieve (public)
    PUT    /api/stores/<store_pk>/products/<pk>/  — update (vendor owner)
    DELETE /api/stores/<store_pk>/products/<pk>/  — delete (vendor owner)
    """

    def get_permissions(self):
        if self.request.method in ('PUT', 'PATCH', 'DELETE'):
            return [IsVendor(), IsStoreOwner()]
        return [IsAuthenticatedOrReadOnly()]

    def _get_product(self, store_pk, pk, request):
        product = get_object_or_404(Product, pk=pk, store__pk=store_pk)
        if request.method in ('PUT', 'PATCH', 'DELETE'):
            self.check_object_permissions(request, product)
        return product

    def get(self, request, store_pk, pk):
        product = get_object_or_404(Product, pk=pk, store__pk=store_pk)
        serializer = ProductSerializer(
            product, context={'request': request}
        )
        return Response(serializer.data)

    def put(self, request, store_pk, pk):
        product = self._get_product(store_pk, pk, request)
        serializer = ProductSerializer(
            product, data=request.data,
            partial=True, context={'request': request}
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(
            serializer.errors, status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, store_pk, pk):
        product = self._get_product(store_pk, pk, request)
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ---------------------------------------------------------------------------
# Reviews
# ---------------------------------------------------------------------------

class ReviewListView(APIView):
    """
    GET /api/stores/<store_pk>/products/<product_pk>/reviews/
    Retrieve all reviews for a product.
    Accessible to authenticated vendors and buyers.
    """

    def get(self, request, store_pk, product_pk):
        product = get_object_or_404(
            Product, pk=product_pk, store__pk=store_pk
        )
        reviews = product.reviews.select_related('reviewer').all()
        serializer = ReviewSerializer(reviews, many=True)
        return Response(serializer.data)
