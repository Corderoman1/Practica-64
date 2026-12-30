from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import user


@admin.register(user)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("Información adicional", {"fields": ("age",)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Información adicional", {"fields": ("age",)}),
    )
