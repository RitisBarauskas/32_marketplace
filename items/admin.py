from django.contrib import admin

from .models import Tag, Category, Manufacture, Item

admin.site.register(Tag)
admin.site.register(Category)
admin.site.register(Manufacture)
admin.site.register(Item)
