from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Category, Supplier, Product

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('category_name', 'created_ed')
    search_fields = ('category_name',)
    list_filter = ('created_ed',)


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'country', 'phone', 'created_ed')
    search_fields = ('company_name', 'country')
    list_filter = ('country',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('product_name', 'supplier', 'category', 'unit_price', 'units_in_stock', 'discontinued')
    search_fields = ('product_name',)
    list_filter = ('category', 'supplier', 'discontinued')


