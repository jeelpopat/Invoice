from django.db import models

class invoice(models.Model):
    invoice_number = models.CharField(max_length=50)
    customer_name = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField(auto_now_add=True)
    is_paid = models.BooleanField(default=False)
    note = models.TextField(blank=True, null=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"Invoice {self.invoice_number} - {self.customer_name}"