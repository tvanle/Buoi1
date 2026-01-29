from .models import Wishlist, WishlistItem


class WishlistDAO:
    @staticmethod
    def get_or_create(customer_id):
        wishlist, _ = Wishlist.objects.get_or_create(customer_id=customer_id)
        return wishlist

    @staticmethod
    def add_item(customer_id, book_id):
        wishlist = WishlistDAO.get_or_create(customer_id)
        item, created = WishlistItem.objects.get_or_create(wishlist=wishlist, book_id=book_id)
        return item, created

    @staticmethod
    def remove_item(customer_id, book_id):
        try:
            wishlist = Wishlist.objects.get(customer_id=customer_id)
            WishlistItem.objects.filter(wishlist=wishlist, book_id=book_id).delete()
            return True
        except Wishlist.DoesNotExist:
            return False

    @staticmethod
    def get_items(customer_id):
        try:
            wishlist = Wishlist.objects.get(customer_id=customer_id)
            return wishlist.items.all()
        except Wishlist.DoesNotExist:
            return []

    @staticmethod
    def is_in_wishlist(customer_id, book_id):
        try:
            wishlist = Wishlist.objects.get(customer_id=customer_id)
            return WishlistItem.objects.filter(wishlist=wishlist, book_id=book_id).exists()
        except Wishlist.DoesNotExist:
            return False
