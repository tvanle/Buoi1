from .models import Notification


class NotificationDAO:
    @staticmethod
    def create(customer_id, title, content, type='system'):
        return Notification.objects.create(
            customer_id=customer_id,
            title=title,
            content=content,
            type=type,
        )

    @staticmethod
    def get_by_customer(customer_id):
        return Notification.objects.filter(customer_id=customer_id)

    @staticmethod
    def get_unread_count(customer_id):
        return Notification.objects.filter(customer_id=customer_id, is_read=False).count()

    @staticmethod
    def mark_as_read(notif_id):
        try:
            n = Notification.objects.get(id=notif_id)
            n.mark_as_read()
            return True
        except Notification.DoesNotExist:
            return False

    @staticmethod
    def mark_all_read(customer_id):
        Notification.objects.filter(customer_id=customer_id, is_read=False).update(is_read=True)
