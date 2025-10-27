from django.contrib import admin
from django.contrib.auth.models import User, Group
from django.contrib.auth.admin import UserAdmin, GroupAdmin

# Registrar los modelos integrados de Django para gestión de usuarios y grupos
admin.site.unregister(User)
admin.site.unregister(Group)

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'is_active', 'is_staff', 'date_joined')
    search_fields = ('username', 'email')
    list_filter = ('is_staff', 'is_superuser', 'groups')
    ordering = ('username',)

@admin.register(Group)
class CustomGroupAdmin(GroupAdmin):
    list_display = ('name',)
