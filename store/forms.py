from django import forms

from .models import Product, Order

class OrderForm(forms.ModelForm):
    """
    Form for creating and updating Order instances.
    """
    class Meta:
        model = Order
        fields = ('first_name', 'last_name', 'address', 'city', 'postal_code', 'country', 'email', 'phone')

class ProductForm(forms.ModelForm):
    """
    Form for creating and updating Product instances.
    """
    class Meta:
        model = Product
        fields = ('category', 'title', 'description', 'price', 'image',)
        widgets = {
            'category': forms.Select(attrs={
                'class': 'w-full p-1 border-2 border-gray-300 rounded'}),
            'title': forms.TextInput(attrs={
                'class': 'w-full p-1 border-2 border-gray-300 rounded'}),
            'description': forms.Textarea(attrs={
                'class': 'w-full p-1 border-2 border-gray-300 rounded'}),
            'price': forms.NumberInput(attrs={
                'class': 'w-full p-1 border-2 border-gray-300 rounded'}),
            'image': forms.ClearableFileInput(attrs={
                'class': 'w-full p-1 border-2 border-gray-300 rounded'}),
        }

