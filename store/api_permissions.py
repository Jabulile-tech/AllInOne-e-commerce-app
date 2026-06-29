from rest_framework.permissions import BasePermission


class IsVendor(BasePermission):
    """Allow access only to authenticated users with role='vendor'."""

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and hasattr(request.user, 'userprofile')
            and request.user.userprofile.role == 'vendor'
        )


class IsStoreOwner(BasePermission):
    """Object-level: vendor must own the store attached to the object."""

    def has_object_permission(self, request, view, obj):
        if hasattr(obj, 'vendor'):
            return obj.vendor == request.user
        if hasattr(obj, 'store'):
            return obj.store.vendor == request.user
        return False
