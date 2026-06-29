from rest_framework import serializers
from .models import Store, Product, Review


class StoreSerializer(serializers.ModelSerializer):
    vendor_username = serializers.ReadOnlyField(source='vendor.username')

    class Meta:
        model = Store
        fields = ['id', 'name', 'description', 'vendor_username', 'created_at']
        read_only_fields = ['id', 'vendor_username', 'created_at']


class ProductSerializer(serializers.ModelSerializer):
    store_name = serializers.ReadOnlyField(source='store.name')
    category_display = serializers.ReadOnlyField(
        source='get_category_display'
    )

    class Meta:
        model = Product
        fields = [
            'id', 'name', 'description', 'price', 'stock',
            'category', 'category_display', 'image',
            'store_name', 'created_at',
        ]
        read_only_fields = [
            'id', 'store_name', 'category_display', 'created_at'
        ]


class ReviewSerializer(serializers.ModelSerializer):
    reviewer_username = serializers.ReadOnlyField(source='reviewer.username')

    class Meta:
        model = Review
        fields = [
            'id', 'rating', 'comment', 'verified',
            'reviewer_username', 'created_at',
        ]
        read_only_fields = [
            'id', 'verified', 'reviewer_username', 'created_at'
        ]
