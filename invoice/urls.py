from django.urls import path
from . import views

app_name = 'invoice'

urlpatterns = [
    path('', views.show_invoice, name='invoice_list'),
    path('create/', views.create_invoice, name='invoice_create'),
    path('<int:pk>/', views.InvoiceDetailView.as_view(), name='invoice_detail'),
    path('<int:pk>/update/', views.update_invoice, name='update_invoice'),
    path('<int:pk>/delete/', views.delete_invoice, name='delete_invoice'),
    path('unpaid/', views.show_unpaid_invoices, name='unpaid_invoices'),
    path('mark_as_paid/<int:pk>/', views.mark_as_paid, name='mark_as_paid'),
]