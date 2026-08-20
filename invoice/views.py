from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import invoice
from .forms import InvoiceForm

def home(request):
    return render(request, 'home.html')


class HomePageView(TemplateView):
    template_name = "home.html"

class InvoiceListView(ListView):
    model = invoice
    template_name = 'invoice/invoice_list.html'
    context_object_name = 'all_invoices'

class UnpaidInvoiceListView(ListView):
    model = invoice
    template_name = 'invoice/invoice_list.html'
    context_object_name = 'unpaid_invoices'

    def get_queryset(self):
        return invoice.objects.filter(is_paid=False)

class InvoiceDetailView(DetailView):
    model = invoice
    template_name = 'invoice/invoice_detail.html'
    context_object_name = 'invoice'

class InvoiceCreateView(CreateView):
    model = invoice
    form_class = InvoiceForm
    template_name = 'invoice/invoice_form.html'
    success_url = reverse_lazy('invoice:invoice_list')

class InvoiceUpdateView(UpdateView):
    model = invoice
    form_class = InvoiceForm
    template_name = 'invoice/invoice_form.html'
    success_url = reverse_lazy('invoice:invoice_list')

class InvoiceDeleteView(DeleteView):
    model = invoice
    template_name = 'invoice/delete_invoice.html'
    success_url = reverse_lazy('invoice:invoice_list')
    context_object_name = 'invoice'

