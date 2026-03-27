from django import forms
from . import models


class CreateProduct(forms.ModelForm):
    class Meta:
        model = models.Product
        fields = ['title', 'description', 'audience', 'category', 'condition', 'size', 'price', 'image']
        labels = {
            'audience': 'Select Gender or Age Group',
            'category': 'Select Category',
            'price': 'Price (US$):',
            'Condition': 'Select Condition',
        }
