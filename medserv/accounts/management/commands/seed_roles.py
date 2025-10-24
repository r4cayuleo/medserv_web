from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from inventory.models import Product

class Command(BaseCommand):
    help = "Crea los grupos de usuarios y asigna los permisos correspondientes del modelo Product."

    def handle(self, *args, **kwargs):
        # Grupos principales
        admin_group, _ = Group.objects.get_or_create(name='ADMIN')
        tecnico_group, _ = Group.objects.get_or_create(name='TECNICO')
        cliente_group, _ = Group.objects.get_or_create(name='CLIENTE')

        # Buscar los permisos del modelo Product
        ct = ContentType.objects.get_for_model(Product)
        perm_codenames = ['view_product', 'add_product', 'change_product', 'delete_product']
        perms = Permission.objects.filter(content_type=ct, codename__in=perm_codenames)

        # Asignar permisos
        admin_group.permissions.set(perms)
        tecnico_group.permissions.set(perms)

        # CLIENTE sin permisos (o solo lectura si lo deseas)
        cliente_group.permissions.clear()
        # Si quieres permitir solo ver productos, descomenta lo siguiente:
        # view_perm = Permission.objects.get(content_type=ct, codename='view_product')
        # cliente_group.permissions.add(view_perm)

        self.stdout.write(self.style.SUCCESS('✅ Grupos y permisos creados/actualizados correctamente.'))
