from django.contrib import admin
from .models import invoice

class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('invoice_number', 'customer_name', 'amount', 'date', 'is_paid')
    list_filter = ('is_paid', 'date')
    search_fields = ('invoice_number', 'customer_name')
    ordering = ('-date',)

admin.site.register(invoice, InvoiceAdmin)

# Register your models here.
