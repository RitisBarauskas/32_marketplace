from django.http import Http404
from django.shortcuts import render

from items.db import DATABASE


def index(request):
    items = DATABASE.get('items', [])
    return render(request, 'index.html', {'items': items})


def item_detail(request, item_id):
    items = DATABASE.get('items', [])
    item = None
    for target_item in items:
        if target_item['id'] == item_id:
            item = target_item
            break

    if item is None:
        raise Http404('Item not found')

    return render(request, 'item_detail.html', {'item': item})


def items_by_category(request, category_id):
    categories = DATABASE.get('categories', [])
    category = None
    for target_category in categories:
        if target_category['id'] == category_id:
            category = target_category
            break

    if categories is None:
        raise Http404('Category not found')

    items = [item for item in DATABASE.get('items', []) if item.get('category_id') == category_id]

    return render(request, 'items_by_category.html', {'items': items, 'category': category})
