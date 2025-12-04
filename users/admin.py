from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """Display settings of the User model in the admin panel."""

    # Fields that will be displayed in the user list
    list_display = ('email', 'is_staff', 'is_active')

    # Поля, доступные для редактирования
    fieldsets = (
        (None, {'fields': ('email', 'password', 'telegram_id')}),
        ('Права доступа', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
    )

    # Fields for creating a new user in the admin panel
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'password1', 'password2', 'is_active', 'is_staff'),
        }),
    )

    search_fields = ('email',)
    ordering = ('email',)
