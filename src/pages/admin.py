from django.contrib import admin

from .models import Provider


# Lets staff add, edit, and remove providers on the admin page
@admin.register(Provider)
class ProviderAdmin(admin.ModelAdmin):
    # Columns in the provider list
    list_display = ("last_name", "first_name", "credentials", "title", "accepting_new_patients")

    # Filter box on the right side
    list_filter = ("accepting_new_patients",)