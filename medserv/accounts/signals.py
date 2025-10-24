# accounts/signals.py
from django.db.models.signals import post_migrate
from django.dispatch import receiver
from django.apps import apps
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType

@receiver(post_migrate)
def create_roles_and_permissions(sender, **kwargs):
    """
    Se ejecuta después de cada app migrada. Solo actuamos cuando la app
    migrada es 'inventory' (donde está el modelo Product).
    """
    app_config = kwargs.get('app_config')
    if not app_config or app_config.label != 'inventory':
        return

    # Obtener el modelo Product de forma segura
    Product = apps.get_model('inventory', 'Product')
    if Product is None:
        return

    ct = ContentType.objects.get_for_model(Product)
    perm_codenames = ['view_product', 'add_product', 'change_product', 'delete_product']
    perms = list(Permission.objects.filter(content_type=ct, codename__in=perm_codenames))

    # Crear/obtener grupos
    admin_group, _ = Group.objects.get_or_create(name='ADMIN')
    tecnico_group, _ = Group.objects.get_or_create(name='TECNICO')
    cliente_group, _ = Group.objects.get_or_create(name='CLIENTE')

    # Asignar permisos
    admin_group.permissions.set(perms)
    tecnico_group.permissions.set(perms)

    # CLIENTE sin permisos
    cliente_group.permissions.clear()
    # Para solo lectura
    # view_perm = next((p for p in perms if p.codename == 'view_product'), None)
    # if view_perm:
    #     cliente_group.permissions.add(view_perm)
