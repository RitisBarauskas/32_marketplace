from django.urls import path

from items.views import index, item_detail, items_by_category, ItemCreateView


app_name = 'items'

urlpatterns = [
    path('', index, name='index'),
    path('<int:item_id>/', item_detail, name='item_detail'),
    path('category/<int:category_id>/items/', items_by_category, name='items_by_category'),
    path('create/', ItemCreateView.as_view(), name='create'),
]
