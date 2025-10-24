from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Product
from django.views.generic import DetailView

class ProductPublicListView(LoginRequiredMixin, ListView):
    """Listado público (solo lectura) para cualquier usuario autenticado."""
    model = Product
    template_name = 'inventory/product_public_list.html'
    context_object_name = 'products'
    paginate_by = 12  # opcional

class ProductDetailView(LoginRequiredMixin, DetailView):
    """Detalle de producto para cualquier usuario autenticado."""
    model = Product
    template_name = 'inventory/product_detail.html'
    context_object_name = 'product'


class ProductListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Product
    template_name = 'inventory/product_list.html'
    context_object_name = 'products'
    permission_required = 'inventory.view_product'
    paginate_by = 10  # opcional

class ProductCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Product
    fields = ['name','sku','category','location','quantity','min_stock','price','status','image']
    template_name = 'inventory/product_form.html'
    success_url = reverse_lazy('inventory:list')
    permission_required = 'inventory.add_product'

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)

class ProductUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Product
    fields = ['name','sku','category','location','quantity','min_stock','price','status','image']
    template_name = 'inventory/product_form.html'
    success_url = reverse_lazy('inventory:list')
    permission_required = 'inventory.change_product'

class ProductDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Product
    template_name = 'inventory/product_confirm_delete.html'
    success_url = reverse_lazy('inventory:list')
    permission_required = 'inventory.delete_product'
