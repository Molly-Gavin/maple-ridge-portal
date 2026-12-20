from django.contrib import admin

from .models import Message, Thread


# Shows a thread's messages right inside the thread's admin page
class MessageInline(admin.TabularInline):
    model = Message
    # extra=0 means no empty blank rows at the bottom
    extra = 0


@admin.register(Thread)
class ThreadAdmin(admin.ModelAdmin):
    list_display = ("subject", "patient", "updated_at")
    inlines = [MessageInline]