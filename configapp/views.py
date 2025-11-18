from django.shortcuts import render, get_object_or_404
from .models import Supplier, Category, Product


def home(request):
    suppliers = Supplier.objects.all()
    categories = Category.objects.all()
    products = Product.objects.all()

    return render(request, "shop.html", {
        "suppliers": suppliers,
        "categories": categories,
        "products": products,
    })


def products_by_category(request, cat_id):
    category = get_object_or_404(Category, id=cat_id)
    filtered_products = Product.objects.filter(category_id=cat_id)

    suppliers = Supplier.objects.all()
    categories = Category.objects.all()

    return render(request, "shop.html", {
        "suppliers": suppliers,
        "categories": categories,
        "products": filtered_products,
        "selected_category": category,
    })
