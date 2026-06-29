from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages


def vendor_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('accounts:login')
        try:
            if request.user.userprofile.is_vendor():
                return view_func(request, *args, **kwargs)
        except Exception:
            pass
        messages.error(request, 'This page is for vendors only.')
        return redirect('home')
    return wrapper


def buyer_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('accounts:login')
        try:
            if request.user.userprofile.is_buyer():
                return view_func(request, *args, **kwargs)
        except Exception:
            pass
        messages.error(request, 'This page is for buyers only.')
        return redirect('home')
    return wrapper
