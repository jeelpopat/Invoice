from django.urls import path
from . import views

app_name = 'invoice'

urlpatterns = [
    path('', views.InvoiceListView.as_view(), name='invoice_list'),
    path('create/', views.InvoiceCreateView.as_view(), name='invoice_create'),
    path('<int:pk>/', views.InvoiceDetailView.as_view(), name='invoice_detail'),
    path('<int:pk>/update/', views.InvoiceUpdateView.as_view(), name='update_invoice'),
    path('<int:pk>/delete/', views.InvoiceDeleteView.as_view(), name='delete_invoice'),
    path('unpaid/', views.UnpaidInvoiceListView.as_view(), name='unpaid_invoices'),
]