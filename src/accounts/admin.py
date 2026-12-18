from django.contrib import admin
# UserAdmin is Django's ready made admin screen for users
from django.contrib.auth.admin import UserAdmin

from .models import User


# Register our User with the admin site, using Django's user screen as a starting point
@admin.register(User)
class CustomUserAdmin(UserAdmin):

    # Add the role field to the page for editing an existing user
    fieldsets = UserAdmin.fieldsets + (
        ("Portal role", {"fields": ("role",)}),
    )

    # Add the role field to the page for creating a new user
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Portal role", {"fields": ("role",)}),
    )

    # Columns shown in the list of users
    list_display = ("username", "first_name", "last_name", "role", "is_staff")

    # Filter box on the right side of the user list
    list_filter = ("role", "is_staff")