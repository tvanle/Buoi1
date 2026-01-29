from .models import Supplier, InventoryStaff, Invoice, BookInvoice


class InventoryDAO:
    @staticmethod
    def create_invoice(supplier_id, staff_id, note=''):
        return Invoice.objects.create(
            supplier_id=supplier_id,
            inventory_staff_id=staff_id,
            note=note,
        )

    @staticmethod
    def add_book_to_invoice(invoice_id, book_id, quantity, price):
        return BookInvoice.objects.create(
            invoice_id=invoice_id,
            book_id=book_id,
            quantity=quantity,
            price=price,
        )

    @staticmethod
    def confirm_invoice(invoice_id):
        try:
            invoice = Invoice.objects.get(id=invoice_id)
            invoice.status = 'confirmed'
            invoice.save()
            invoice.calculate_total()
            return invoice
        except Invoice.DoesNotExist:
            return None

    @staticmethod
    def import_books(invoice_id):
        try:
            invoice = Invoice.objects.get(id=invoice_id)
            for item in invoice.items.all():
                item.book.increase_stock(item.quantity)
            invoice.status = 'received'
            invoice.save()
            return True
        except Invoice.DoesNotExist:
            return False

    @staticmethod
    def get_all_invoices():
        return Invoice.objects.all().order_by('-created_at')

    @staticmethod
    def get_all_suppliers():
        return Supplier.objects.filter(is_active=True)
