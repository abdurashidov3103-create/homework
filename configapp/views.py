
from .models import *
from django.shortcuts import render, redirect
from .forms import CategoryForm

def category_create(request):
    if request.method == "POST":
        form = CategoryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("category-list")
    else:
        form = CategoryForm()

    return render(request, "category_form.html", {"form": form})
def category_list(request):
    categories = Category.objects.all()
    return render(request, "category_list.html", {"categories": categories})
