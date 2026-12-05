from django import forms
from .models import Client, Category, Product


class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        exclude = ('created', 'updated')


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        exclude = ('created', 'updated')

class DocumentForm(forms.Form):
    file = forms.FileField()