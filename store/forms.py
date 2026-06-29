from django import forms
from .models import Store, Product, Review


class StoreForm(forms.ModelForm):
    class Meta:
        model = Store
        fields = ['name', 'description']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'stock', 'category', 'image']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']
        STAR_CHOICES = [
            (i, f'{i} star{"s" if i > 1 else ""}') for i in range(1, 6)
        ]
        widgets = {
            'comment': forms.Textarea(attrs={'rows': 4}),
            'rating': forms.Select(choices=STAR_CHOICES),
        }
