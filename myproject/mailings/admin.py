from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ("email", "is_staff", "is_active")
    ordering = ("email",)
    search_fields = ("email",)
    fieldsets = UserAdmin.fieldsets + (
        ("Дополнительно", {"fields": ("phone", "tg_name", "avatar", "country", "token")}),
    )
