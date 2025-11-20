import re
from django import forms
from django.core.exceptions import ValidationError
from .models import Category, Supplier, Product


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'
        widgets = {
            'category_name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'picture': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }

    def clean_category_name(self):
        name = self.cleaned_data['category_name']
        if re.match(r'\d', name):
            raise ValidationError("Kategoriya nomi raqam bilan boshlanmasin!")
        return name


class SupplierForm(forms.ModelForm):
    class Meta:
        model = Supplier
        fields = '__all__'
        widgets = {
            'company_name': forms.TextInput(attrs={'class': 'form-control'}),
            'contact_name': forms.TextInput(attrs={'class': 'form-control'}),
            'contact_title': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'region': forms.TextInput(attrs={'class': 'form-control'}),
            'postal_code': forms.TextInput(attrs={'class': 'form-control'}),
            'country': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'fax': forms.TextInput(attrs={'class': 'form-control'}),
            'homepage': forms.URLInput(attrs={'class': 'form-control'}),
        }

    def clean_company_name(self):
        name = self.cleaned_data['company_name']
        if len(name) < 3:
            raise ValidationError("Kompaniya nomi juda qisqa!")
        return name


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = '__all__'
        widgets = {
            'product_name': forms.TextInput(attrs={'class': 'form-control'}),
            'supplier': forms.Select(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'quantity_per_unit': forms.TextInput(attrs={'class': 'form-control'}),
            'unit_price': forms.NumberInput(attrs={'class': 'form-control'}),
            'units_in_stock': forms.NumberInput(attrs={'class': 'form-control'}),
            'units_on_order': forms.NumberInput(attrs={'class': 'form-control'}),
            'reorder_level': forms.NumberInput(attrs={'class': 'form-control'}),
            'discontinued': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def clean_unit_price(self):
        price = self.cleaned_data['unit_price']
        if price is not None and price < 0:
            raise ValidationError("Narx manfiy bo‘lishi mumkin emas!")
        return price

    def clean_units_in_stock(self):
        stock = self.cleaned_data['units_in_stock']
        if stock < 0:
            raise ValidationError("Ombordagi son manfiy bo‘lmaydi!")
        return stock
