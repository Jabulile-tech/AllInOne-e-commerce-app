from django.contrib import admin
from .models import Store, Product, Order, OrderItem, Review


class ProductInline(admin.TabularInline):
    model = Product
    extra = 0


@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):
    list_display = ('name', 'vendor', 'created_at')
    search_fields = ('name', 'vendor__username')
    inlines = [ProductInline]


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'store', 'category', 'price', 'stock', 'created_at')
    list_filter = ('category', 'store')
    search_fields = ('name',)


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('subtotal',)

    def subtotal(self, obj):
        return obj.subtotal()


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('pk', 'buyer', 'total', 'created_at')
    search_fields = ('buyer__username',)
    inlines = [OrderItemInline]


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('product', 'reviewer', 'rating', 'verified', 'created_at')
    list_filter = ('verified', 'rating')
    search_fields = ('reviewer__username', 'product__name')
