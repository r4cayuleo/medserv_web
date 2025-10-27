from django.urls import path
from .views import (
    ProductListView, ProductCreateView, ProductUpdateView, ProductDeleteView,
    ProductPublicListView, ProductDetailView
)

app_name = 'inventory'

urlpatterns = [
    # Catálogo (para cualquier usuario logeado)
    path('catalog/', ProductPublicListView.as_view(), name='public_list'),
    path('<int:pk>/', ProductDetailView.as_view(), name='detail'),

    # Inventario (CRUD con permisos)
    path('', ProductListView.as_view(), name='list'),
    path('new/', ProductCreateView.as_view(), name='create'),
    path('<int:pk>/edit/', ProductUpdateView.as_view(), name='edit'),
    path('<int:pk>/delete/', ProductDeleteView.as_view(), name='delete'),
]