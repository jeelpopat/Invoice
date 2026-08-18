from django.shortcuts import get_object_or_404, redirect, render
from django.views.generic import TemplateView, DetailView
from .models import invoice

def create_invoice(request):
    if request.method == "POST":
        invoice.objects.create(
            invoice_number=request.POST.get("invoice_number"),
            customer_name=request.POST.get("customer_name"),
            amount=request.POST.get("amount") or 0.00,
            note=request.POST.get("note", ""),
            is_paid=request.POST.get("is_paid") == "on"
        )
        return redirect('invoice:invoice_list')
    return render(request, 'invoice/invoice_form.html')

def show_one_invoice(request, pk):
    invoice_obj = get_object_or_404(invoice, pk=pk)
    return render(request, 'invoice/invoice_detail.html', {'invoice': invoice_obj})

def show_unpaid_invoices(request):
    unpaid_invoices = invoice.objects.filter(is_paid=False)
    return render(request, 'invoice/invoice_list.html', {'unpaid_invoices': unpaid_invoices})

def mark_as_paid(request, pk):
    invoice.objects.filter(pk=pk).update(is_paid=True)
    return redirect('invoice:invoice_list')

def show_invoice(request):
    all_invoices = invoice.objects.all()
    return render(request, 'invoice/invoice_list.html', {'all_invoices': all_invoices})

def update_invoice(request, pk):
    invoice_obj = get_object_or_404(invoice, pk=pk)
    if request.method == "POST":
        invoice_obj.invoice_number = request.POST.get("invoice_number")
        invoice_obj.customer_name = request.POST.get("customer_name")
        invoice_obj.amount = request.POST.get("amount") or 0.00
        invoice_obj.note = request.POST.get("note", "")
        invoice_obj.is_paid = request.POST.get("is_paid") == "on"
        invoice_obj.save()
        return redirect('invoice:invoice_list')
    return render(request, "invoice/invoice_form.html", {"invoice": invoice_obj})

def delete_invoice(request, pk):
    invoice_obj = get_object_or_404(invoice, pk=pk)
    if request.method == "POST":
        invoice_obj.delete()
        return redirect('invoice:invoice_list')
    return render(request, "invoice/delete_invoice.html", {"invoice": invoice_obj})

class HomePageView(TemplateView):
    template_name = "home.html"

class InvoiceDetailView(DetailView):
    model = invoice
    template_name = 'invoice/invoice_detail.html'
    context_object_name = 'invoice'