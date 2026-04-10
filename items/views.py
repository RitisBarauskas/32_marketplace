from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.views.generic import CreateView

from .models import Item, Category


def index(request):
    items = Item.objects.all()

    return render(request, 'items/index.html', {'items': items})


def item_detail(request, item_id):
    item = get_object_or_404(Item, id=item_id)

    return render(request, 'items/item_detail.html', {'item': item})


def items_by_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)

    items = category.items.all()

    return render(request, 'items/items_by_category.html', {'items': items, 'category': category})


class ItemCreateView(CreateView):
    model = Item
    fields = (
        'name',
        'description',
        'price',
        'tags',
        'category',
        'details',
        'manufacture',
    )

    def get_success_url(self):
        return reverse('items:index')

    def form_valid(self, form):
        item = form.save(commit=False)
        item.creator = self.request.user
        item.save()

        return super().form_valid(form)
