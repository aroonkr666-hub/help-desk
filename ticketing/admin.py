from django.contrib import admin
from .models import Ticket

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ('title', 'priority', 'status', 'assigned_to', 'created_at')
    list_filter = ('priority', 'status', 'assigned_to')
    search_fields = ('title', 'description')