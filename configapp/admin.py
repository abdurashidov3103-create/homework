from django.contrib import admin

# Register your models here.
from django.contrib import admin

# Register your models here.
from .models import *
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id','category_name','created_ed')
    list_display_links = ['category_name','created_ed','id']
    search_fields = ['category_name']
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id','product_name')
    search_fields = ['product_name']
class SupplierAdmin(admin.ModelAdmin):
    list_display = ('id','company_name')
    search_fields = ['company_name']

admin.site.register(Category,CategoryAdmin)
admin.site.register(Product,ProductAdmin)
admin.site.register(Supplier,SupplierAdmin)

