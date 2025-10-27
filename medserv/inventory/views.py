from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Product

# Catálogo (tarjetas)
class ProductPublicListView(LoginRequiredMixin, ListView):
    model = Product
    template_name = 'inventory/product_public_list.html'  # << tarjetas
    context_object_name = 'products'
    paginate_by = 12

class ProductDetailView(LoginRequiredMixin, DetailView):
    model = Product
    template_name = 'inventory/product_detail.html'
    context_object_name = 'product'

# Inventario (tabla + botón agregar)
class ProductListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Product
    template_name = 'inventory/product_list.html'         # << tabla CRUD
    context_object_name = 'products'
    permission_required = 'inventory.view_product'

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
