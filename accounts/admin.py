from django.contrib import admin
from .models import UserProfile, ResetToken


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role')
    list_filter = ('role',)
    search_fields = ('user__username', 'user__email')


@admin.register(ResetToken)
class ResetTokenAdmin(admin.ModelAdmin):
    list_display = ('user', 'expiry_date', 'used')
    list_filter = ('used',)
    search_fields = ('user__username',)
